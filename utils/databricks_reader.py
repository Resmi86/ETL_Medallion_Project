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



