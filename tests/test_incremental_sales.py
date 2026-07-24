from utils.databricks_reader import execute_scalar_query
from utils.databricks_reader import (
    get_updated_order_ids,
    get_transformed_vs_silver)
from utils.databricks_reader import get_insert_order_ids
from utils.databricks_reader import   get_transformed_vs_silver_hash


def test_watermark_validation():

    # Verify the pipeline exists in the watermark table
    pipeline_query = """
        SELECT COUNT(*)
        FROM qa_catalog.etl_testing_schema.etl_watermark
        WHERE pipeline_name = 'silver_sales'
    """

    pipeline_count = execute_scalar_query(pipeline_query)

    assert pipeline_count == 1, (
        "Pipeline 'silver_sales' not found in watermark table."
    )

    # Expected watermark (latest successfully processed record)
    expected_query = """
        SELECT MAX(last_updated)
        FROM qa_catalog.etl_testing_schema.silver_sales
    """

    expected_timestamp = execute_scalar_query(expected_query)

    # Actual watermark stored in the control table
    actual_query = """
        SELECT last_processed_timestamp
        FROM qa_catalog.etl_testing_schema.etl_watermark
        WHERE pipeline_name = 'silver_sales'
    """

    actual_timestamp = execute_scalar_query(actual_query)

    assert actual_timestamp == expected_timestamp, (
        f"Watermark validation failed. "
        f"Expected: {expected_timestamp}, "
        f"Actual: {actual_timestamp}"
    )


def test_remove_null_customer():

    query = """
        SELECT COUNT(*)
        FROM qa_catalog.etl_testing_schema.silver_sales
        WHERE customer_id IS NULL
    """

    null_count = execute_scalar_query(query)

    assert null_count == 0, (
        f"Found {null_count} records with NULL customer_id in silver_sales."
    )


def test_remove_negative_amount():
        query = """
            SELECT COUNT(*)
            FROM qa_catalog.etl_testing_schema.silver_sales
            WHERE amount <= 0
        """

        negative_count = execute_scalar_query(query)

        assert negative_count == 0, (
            f"Found {negative_count} records with negative or zero amount in silver_sales."
        )


def test_customer_id_uppercase():

    query = """
        SELECT COUNT(*)
        FROM qa_catalog.etl_testing_schema.silver_sales
        WHERE customer_id <> UPPER(customer_id)
    """

    lowercase_count = execute_scalar_query(query)

    assert lowercase_count == 0, (
        f"Found {lowercase_count} customer_id values that are not uppercase."
    )


def test_remove_duplicate_orders():

    query = """
        SELECT COUNT(*)
        FROM (
            SELECT order_id
            FROM qa_catalog.etl_testing_schema.silver_sales
            GROUP BY order_id
            HAVING COUNT(*) > 1
        ) duplicates
    """

    duplicate_count = execute_scalar_query(query)

    assert duplicate_count == 0, (
        f"Found {duplicate_count} duplicate order_id values in silver_sales."
    )


def test_referential_integrity():

    query = """
        SELECT COUNT(*)
        FROM qa_catalog.etl_testing_schema.silver_sales s
        LEFT JOIN qa_catalog.etl_testing_schema.silver_customers c
        ON s.customer_id = c.customer_id
        WHERE c.customer_id IS NULL
    """

    invalid_customer_count = execute_scalar_query(query)

    assert invalid_customer_count == 0, (
        f"Found {invalid_customer_count} records with invalid customer_id in silver_sales."
    )


def test_merge_update():

    updated_orders = get_updated_order_ids()

    assert len(updated_orders) > 0, (
        "No updated records were found. Unable to validate the MERGE UPDATE operation."
    )

    for order_id in updated_orders:

        result = get_transformed_vs_silver(order_id)

        assert result, (
            f"No matching Silver record found for updated order {order_id}."
        )

        row = result[0]

        assert row.bronze_customer == row.silver_customer, (
            f"Customer ID mismatch for order {order_id}"
        )

        assert row.bronze_product == row.silver_product, (
            f"Product ID mismatch for order {order_id}"
        )

        assert row.bronze_amount == row.silver_amount, (
            f"Amount mismatch for order {order_id}"
        )

        assert row.bronze_order_date == row.silver_order_date, (
            f"Order Date mismatch for order {order_id}"
        )

        assert row.bronze_last_updated == row.silver_last_updated, (
            f"Last Updated mismatch for order {order_id}"
        )


def test_merge_insert():

    insert_orders = get_insert_order_ids()
    print(f"Insert Order IDs: {insert_orders}")

    assert len(insert_orders) > 0, (
        "No insert records were found. Unable to validate the MERGE INSERT operation."
    )

    for order_id in insert_orders:

        result = get_transformed_vs_silver(order_id)

        assert result, (
            f"No matching Silver record found for inserted order {order_id}."
        )

        row = result[0]

        assert row.bronze_customer == row.silver_customer, (
            f"Customer ID mismatch for inserted order {order_id}"
        )

        assert row.bronze_product == row.silver_product, (
            f"Product ID mismatch for inserted order {order_id}"
        )

        assert row.bronze_amount == row.silver_amount, (
            f"Amount mismatch for inserted order {order_id}"
        )

        assert row.bronze_order_date == row.silver_order_date, (
            f"Order Date mismatch for inserted order {order_id}"
        )

        assert row.bronze_last_updated == row.silver_last_updated, (
            f"Last Updated mismatch for inserted order {order_id}"
        )


def test_transformed_to_silver_reconciliation():

    result = get_transformed_vs_silver_hash()

    assert len(result) > 0, "No records found for reconciliation."

    for row in result:

        assert row.silver_hash is not None, (
            f"Order ID {row.order_id} from the current batch is missing in Silver."
        )

        assert row.transformed_hash == row.silver_hash, (
            f"Data mismatch for Order ID {row.order_id}."
        )