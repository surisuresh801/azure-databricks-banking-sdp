from pyspark import pipelines as dp
from pyspark.sql import functions as F

# Development default uses a dedicated Volume folder containing only CDC JSON files.
# Override this path for another environment, e.g. an ADLS Gen2 ABFSS path.
SOURCE_PATH = spark.conf.get(
    "pipeline.source.customer_changes_path",
    "/Volumes/deltacatalog/banking_sdp/source/banking_sdp_source_data/customer_changes",
)


@dp.table(
    name="bronze_customer_changes",
    comment="Raw customer change events ingested incrementally using Auto Loader",
)
def bronze_customer_changes():
    return (
        spark.readStream
        .format("cloudFiles")
        .option("cloudFiles.format", "json")
        .option("cloudFiles.inferColumnTypes", "true")
        .load(SOURCE_PATH)
        .withColumn("updated_timestamp", F.to_timestamp("updated_timestamp"))
        .withColumn("ingestion_ts", F.current_timestamp())
        .withColumn("source_file", F.col("_metadata.file_path"))
    )
