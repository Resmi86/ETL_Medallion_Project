from pyspark.sql import SparkSession


def get_spark():
    spark = SparkSession.builder \
        .appName("ETL_Testing") \
        .master("local[*]") \
        .getOrCreate()

    return spark

