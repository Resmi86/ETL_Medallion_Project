from utils.databricks_reader import get_table_count
from utils.databricks_reader import get_table_schema


def test_bronze_sales_count():

    bronze_count = get_table_count(
        "qa_catalog.etl_testing_schema.bronze_sales"
    )

    assert bronze_count == 10


def test_bronze_sales_schema():

    schema = get_table_schema(
        "qa_catalog.etl_testing_schema.bronze_sales"
    )

    actual_columns = [row.col_name for row in schema]

    expected_columns = [
        "order_id",
        "customer_id",
        "product_id",
        "amount",
        "order_date",
        "last_updated"
    ]

    assert actual_columns == expected_columns


def test_bronze_sales_datatypes():

    schema = get_table_schema(
        "qa_catalog.etl_testing_schema.bronze_sales"
    )

    actual_datatypes = {
        row.col_name: row.data_type
        for row in schema
    }

    expected_datatypes = {
        "order_id": "int",
        "customer_id": "string",
        "product_id": "string",
        "amount": "int",
        "order_date": "date",
        "last_updated": "timestamp"
    }

    assert actual_datatypes == expected_datatypes





