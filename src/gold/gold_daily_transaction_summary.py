from pyspark import pipelines as dp
from pyspark.sql import functions as F


@dp.materialized_view(
    name="gold_daily_transaction_summary",
    comment="Daily summary of successful banking transactions",
)
def gold_daily_transaction_summary():
    return (
        spark.read.table("silver_transactions")
        .filter(F.col("transaction_status") == "SUCCESS")
        .withColumn(
            "transaction_date",
            F.to_date(F.col("transaction_timestamp")),
        )
        .groupBy("transaction_date")
        .agg(
            F.count("transaction_id").alias("total_transactions"),
            F.sum("amount").alias("total_transaction_amount"),
            F.avg("amount").alias("average_transaction_amount"),
            F.countDistinct("customer_id").alias("unique_customers"),
        )
    )
