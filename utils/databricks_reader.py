from utils.databricks_connection import get_connection


def get_table_count(table_name):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(f"""
        SELECT COUNT(*)
        FROM {table_name}
    """)

    count = cursor.fetchall()[0][0]

    cursor.close()
    conn.close()

    return count


def get_table_schema(table_name):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(f"""
        DESCRIBE {table_name}
    """)

    schema = cursor.fetchall()
    cursor.close()
    conn.close()
    return schema


def get_filtered_count(table_name, condition):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(f"""
        SELECT COUNT(*)
        FROM {table_name}
        WHERE {condition}
    """)

    count = cursor.fetchall()[0][0]

    cursor.close()
    conn.close()

    return count


def get_column_names(table_name):

    schema = get_table_schema(table_name)

    return [row.col_name for row in schema]


def get_duplicate_count(table_name, column_name):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(f"""
        SELECT COUNT(*)
        FROM (
            SELECT {column_name}
            FROM {table_name}
            GROUP BY {column_name}
            HAVING COUNT(*) > 1
        )
    """)

    duplicate_count = cursor.fetchall()[0][0]

    cursor.close()
    conn.close()

    return duplicate_count


def execute_scalar_query(query):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(query)

    result = cursor.fetchall()[0][0]

    cursor.close()
    conn.close()

    return result


def execute_query(query):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(query)

    result = cursor.fetchall()

    cursor.close()
    conn.close()

    return result


def get_updated_order_ids():

    query = """
        SELECT t.order_id
        FROM qa_catalog.etl_testing_schema.transformed_sales t

        INNER JOIN (
            SELECT order_id
            FROM qa_catalog.etl_testing_schema.bronze_sales
            GROUP BY order_id
            HAVING COUNT(*) > 1
        ) b
        ON t.order_id = b.order_id
    """

    result = execute_query(query)

    return [row.order_id for row in result]


def get_transformed_vs_silver(order_id):

    query = f"""
        WITH latest_bronze AS (

            SELECT *
            FROM qa_catalog.etl_testing_schema.bronze_sales
            WHERE order_id = {order_id}
            ORDER BY last_updated DESC
            LIMIT 1

        )

        SELECT

            b.customer_id AS bronze_customer,
            s.customer_id AS silver_customer,

             b.product_id AS bronze_product,
            s.product_id AS silver_product,

            b.amount AS bronze_amount,
            s.amount AS silver_amount,

            b.order_date AS bronze_order_date,
            s.order_date AS silver_order_date,

            b.last_updated AS bronze_last_updated,
            s.last_updated AS silver_last_updated

        FROM latest_bronze b

        INNER JOIN qa_catalog.etl_testing_schema.silver_sales s
            ON b.order_id = s.order_id
    """

    return execute_query(query)


def get_insert_order_ids():

    query = """
        SELECT t.order_id
        FROM qa_catalog.etl_testing_schema.transformed_sales t

        INNER JOIN (
            SELECT order_id
            FROM qa_catalog.etl_testing_schema.bronze_sales
            GROUP BY order_id
            HAVING COUNT(*) = 1
        ) b
        ON t.order_id = b.order_id
    """

    result = execute_query(query)

    return [row.order_id for row in result]


def get_transformed_vs_silver_hash():

    query = """

        SELECT

            t.order_id,

            SHA2(
                CONCAT_WS('|',
                    CAST(t.order_id AS STRING),
                    COALESCE(t.customer_id, '<NULL>'),
                    COALESCE(t.product_id, '<NULL>'),
                    COALESCE(CAST(t.amount AS STRING), '<NULL>'),
                    COALESCE(CAST(t.order_date AS STRING), '<NULL>'),
                    COALESCE(CAST(t.last_updated AS STRING), '<NULL>')
                ),
                256
            ) AS transformed_hash,

            SHA2(
                CONCAT_WS('|',
                    CAST(s.order_id AS STRING),
                    COALESCE(s.customer_id, '<NULL>'),
                    COALESCE(s.product_id, '<NULL>'),
                    COALESCE(CAST(s.amount AS STRING), '<NULL>'),
                    COALESCE(CAST(s.order_date AS STRING), '<NULL>'),
                    COALESCE(CAST(s.last_updated AS STRING), '<NULL>')
                ),
                256
            ) AS silver_hash

        FROM qa_catalog.etl_testing_schema.transformed_sales t

        LEFT JOIN qa_catalog.etl_testing_schema.silver_sales s
            ON t.order_id = s.order_id

    """

    return execute_query(query)