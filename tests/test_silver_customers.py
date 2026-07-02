from utils.databricks_reader import get_table_count
from utils.databricks_reader import get_table_schema
from utils.databricks_reader import get_filtered_count
from utils.databricks_reader import get_column_names



def test_silver_customer_nulls():

    null_count = get_filtered_count(
        "qa_catalog.etl_testing_schema.silver_customers",
        "customer_name IS NULL"
    )

    assert null_count == 0


def test_silver_customer_schema():

    actual_columns = get_column_names(
        "qa_catalog.etl_testing_schema.silver_customers"
    )

    expected_columns = [
        "city",
        "customer_id",
        "customer_name"
    ]

    assert actual_columns == expected_columns


def test_silver_customer_count():

    bronze_count = get_table_count(
        "qa_catalog.etl_testing_schema.bronze_customers"
    )

    rejected_count = get_filtered_count(
        "qa_catalog.etl_testing_schema.bronze_customers",
        "customer_name IS NULL"
    )

    silver_count = get_table_count(
        "qa_catalog.etl_testing_schema.silver_customers"
    )

    expected_count = bronze_count - rejected_count

    assert silver_count == expected_count

