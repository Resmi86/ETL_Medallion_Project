from utils.databricks_reader import get_duplicate_count
from utils.databricks_reader import get_filtered_count
from utils.databricks_reader import execute_scalar_query


def test_silver_sales_nulls():

    null_count = get_filtered_count(
        "qa_catalog.etl_testing_schema.silver_sales",
        "customer_id IS NULL"
    )

    assert null_count == 0


def test_silver_sales_duplicates():

    duplicate_count = get_duplicate_count(
        "qa_catalog.etl_testing_schema.silver_sales",
        "order_id"
    )

    assert duplicate_count == 0


def test_silver_sales_amount_validation():

    invalid_amount_count = get_filtered_count(
        "qa_catalog.etl_testing_schema.silver_sales",
        "amount <= 0"
    )

    assert invalid_amount_count == 0


def test_silver_sales_uppercase_customer_id():

    lowercase_count = get_filtered_count(
        "qa_catalog.etl_testing_schema.silver_sales",
        "customer_id <> UPPER(customer_id)"
    )

    assert lowercase_count == 0


def test_silver_sales_referential_integrity():

    invalid_customer_count = execute_scalar_query("""
        SELECT COUNT(*)
        FROM qa_catalog.etl_testing_schema.silver_sales s
        LEFT ANTI JOIN qa_catalog.etl_testing_schema.silver_customers c
        ON s.customer_id = c.customer_id
    """)

    assert invalid_customer_count == 0

