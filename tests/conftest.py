import pytest
from utils.spark_session import get_spark


@pytest.fixture(scope="session")
def spark():
    spark_session = get_spark()

    yield spark_session

    spark_session.stop()
