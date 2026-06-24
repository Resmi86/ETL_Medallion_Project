from databricks import sql
from config import SERVER_HOSTNAME, HTTP_PATH, ACCESS_TOKEN


def get_connection():
    return sql.connect(
        server_hostname=SERVER_HOSTNAME,
        http_path=HTTP_PATH,
        access_token=ACCESS_TOKEN
    )
