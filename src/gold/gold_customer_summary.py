from pyspark import pipelines as dp
from pyspark.sql import functions as F


@dp.materialized_view(
    name="gold_customer_summary",
    comment="Customer-level transaction metrics",
)
def gold_customer_summary():
    return (
        spark.read.table("silver_transactions")
        .groupBy("customer_id")
        .agg(
            F.count("transaction_id").alias("total_transactions"),
            F.sum("amount").alias("total_transaction_amount"),
            F.avg("amount").alias("average_transaction_amount"),
            F.max("amount").alias("maximum_transaction_amount"),
        )
    )
