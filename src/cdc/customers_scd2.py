from pyspark import pipelines as dp
from pyspark.sql import functions as F

# Declare the streaming target separately. AUTO CDC populates this target.
dp.create_streaming_table(
    name="customers_scd2",
    comment="Customer dimension retaining historical versions using SCD Type 2",
)

dp.create_auto_cdc_flow(
    target="customers_scd2",
    source="bronze_customer_changes",
    keys=["customer_id"],
    sequence_by=F.col("sequence_num"),
    apply_as_deletes=F.expr("operation = 'DELETE'"),
    except_column_list=[
        "operation",
        "sequence_num",
        "updated_timestamp",
        "ingestion_ts",
        "source_file",
    ],
    stored_as_scd_type=2,
)
