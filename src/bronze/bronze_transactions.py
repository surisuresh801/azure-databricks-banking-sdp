from pyspark import pipelines as dp
from pyspark.sql import functions as F

# Development default uses a Unity Catalog Volume.
# Override this path for another environment, e.g. an ADLS Gen2 ABFSS path.
SOURCE_PATH = spark.conf.get(
    "pipeline.source.transactions_path",
    "/Volumes/deltacatalog/banking_sdp/source/banking_sdp_source_data/transactions",
)


@dp.table(
    name="bronze_transactions",
    comment="Raw banking transaction data ingested incrementally using Auto Loader",
)
def bronze_transactions():
    return (
        spark.readStream
        .format("cloudFiles")
        .option("cloudFiles.format", "json")
        .option("cloudFiles.inferColumnTypes", "true")
        .option("cloudFiles.schemaEvolutionMode", "addNewColumns")
        .load(SOURCE_PATH)
        .withColumn("ingestion_ts", F.current_timestamp())
        .withColumn("source_file", F.col("_metadata.file_path"))
    )
