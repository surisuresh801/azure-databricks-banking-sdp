from pyspark import pipelines as dp
from pyspark.sql import functions as F


@dp.materialized_view(
    name="gold_merchant_summary",
    comment="Transaction metrics grouped by merchant category",
)
def gold_merchant_summary():
    return (
        spark.read.table("silver_transactions")
        .groupBy("merchant_category")
        .agg(
            F.count("transaction_id").alias("total_transactions"),
            F.sum("amount").alias("total_transaction_amount"),
            F.avg("amount").alias("average_transaction_amount"),
        )
    )
