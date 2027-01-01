from pyspark import pipelines as dp
from pyspark.sql import functions as F


@dp.table(
    name="silver_transactions",
    comment="Cleansed, deduplicated and quality-validated banking transactions",
)
@dp.expect_or_drop(
    "valid_transaction_id",
    "transaction_id IS NOT NULL AND transaction_id != ''",
)
@dp.expect_or_drop(
    "valid_customer_id",
    "customer_id IS NOT NULL",
)
@dp.expect_or_drop(
    "valid_amount",
    "amount > 0",
)
@dp.expect_or_drop(
    "valid_transaction_timestamp",
    "transaction_timestamp IS NOT NULL",
)
@dp.expect(
    "valid_transaction_status",
    "transaction_status IN ('SUCCESS', 'FAILED', 'PENDING')",
)
def silver_transactions():
    return (
        spark.readStream.table("bronze_transactions")
        .withColumn("transaction_id", F.trim(F.col("transaction_id")))
        .withColumn("card_id", F.trim(F.col("card_id")))
        .withColumn("merchant", F.trim(F.col("merchant")))
        .withColumn(
            "transaction_timestamp",
            F.to_timestamp(F.col("transaction_timestamp")),
        )
        .withColumn(
            "transaction_status",
            F.upper(F.trim(F.col("transaction_status"))),
        )
        .dropDuplicates(["transaction_id"])
        .withColumn("silver_processed_ts", F.current_timestamp())
    )
