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