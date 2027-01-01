# Azure Databricks Banking Lakeflow SDP

An end-to-end learning project demonstrating a banking data pipeline using **Azure Databricks Lakeflow Spark Declarative Pipelines (SDP)**, Auto Loader, Delta tables, data quality expectations, CDC/SCD Type 2, and Gold-layer analytics.

> **Project status:** Core pipeline patterns have been implemented and exercised in an Azure Databricks workspace. This repository organizes the project code and documents how to configure it for another environment. Review the configuration and runtime requirements before deploying.

## Architecture

```text
JSON source files (ADLS Gen2 / Unity Catalog Volume)
                     |
                     v
          Bronze - Auto Loader
                     |
                     v
       Silver - cleansing + quality
                     |
          +----------+-----------+
          |                      |
          v                      v
   Gold aggregations       Customer CDC events
                                 |
                                 v
                         AUTO CDC / SCD Type 2
```

### Layers

| Layer | Dataset | Purpose |
|---|---|---|
| Bronze | `bronze_transactions` | Incremental ingestion of transaction JSON files |
| Bronze | `bronze_customer_changes` | Incremental ingestion of customer change events |
| Silver | `silver_transactions` | Standardization, timestamp parsing, deduplication and data quality |
| CDC | `customers_scd2` | Apply customer change events and retain historical versions |
| Gold | `gold_daily_transaction_summary` | Daily successful transaction metrics |
| Gold | `gold_customer_summary` | Customer-level transaction metrics |
| Gold | `gold_merchant_summary` | Merchant-category transaction metrics |

## Technology

- Azure Databricks Lakeflow Spark Declarative Pipelines
- Python pipeline API: `from pyspark import pipelines as dp`
- Apache Spark / PySpark DataFrames
- Auto Loader (`cloudFiles`)
- Delta Lake
- Unity Catalog
- Lakeflow expectations and AUTO CDC
- Azure Data Lake Storage Gen2 (production-style source option)

## Repository layout

```text
.
├── README.md
├── .gitignore
├── src/
│   ├── bronze/
│   │   ├── bronze_transactions.py
│   │   └── bronze_customer_changes.py
│   ├── silver/
│   │   └── silver_transactions.py
│   ├── cdc/
│   │   └── customers_scd2.py
│   └── gold/
│       ├── gold_daily_transaction_summary.py
│       ├── gold_customer_summary.py
│       └── gold_merchant_summary.py
├── sql/
│   └── README.md
├── data/
│   └── README.md
└── resources/
    └── README.md
```

## Source data

The learning project uses synthetic banking-style data. Expected input folders:

- Transactions: JSON files containing `transaction_id`, `customer_id`, `card_id`, `amount`, `merchant`, `merchant_category`, `transaction_status`, and `transaction_timestamp`.
- Customer changes: JSON files containing `customer_id`, `customer_name`, `city`, `email`, `branch_id`, `operation`, `sequence_num`, and `updated_timestamp`.

Do not commit real customer information, bank data, account identifiers, credentials, access tokens, or production files to this repository.

## Configure source paths

The Python examples default to the Unity Catalog Volume folders used during development:

```text
/Volumes/deltacatalog/banking_sdp/source/banking_sdp_source_data/transactions
/Volumes/deltacatalog/banking_sdp/source/banking_sdp_source_data/customer_changes
```

For an ADLS Gen2 deployment, change the corresponding source path to an ABFSS path, for example:

```text
abfss://<container>@<storage-account>.dfs.core.windows.net/<folder>/
```

The Databricks workspace must already have authorized access to that storage path. Prefer Unity Catalog storage credentials backed by an Azure Databricks Access Connector managed identity, an external location, and appropriate Unity Catalog grants. A path change alone does not grant storage access.

## Deploy in Databricks

1. Create or select a Unity Catalog catalog and schema for the pipeline target.
2. Upload the synthetic source files to the configured Volume or ADLS Gen2 folders.
3. Create a Lakeflow pipeline and add the Python files under `src/` as pipeline libraries.
4. Configure the pipeline catalog and target schema.
5. Configure the source paths for your environment.
6. Run a pipeline update and validate the Bronze, Silver, CDC, and Gold datasets.

The examples use Lakeflow-specific features such as expectations and AUTO CDC. They are not intended to be run unchanged on every open-source Apache Spark SDP distribution.

## Important implementation notes

- Auto Loader incrementally discovers files; it does not deduplicate business records inside those files.
- The Silver example deduplicates by `transaction_id`. For long-running streams, design a watermark or another bounded-state strategy appropriate to the source's lateness and replay requirements.
- The CDC example orders events by `sequence_num`. In production, ensure the ordering key is unique and correctly ordered per business key; a composite sequence may be needed.
- SCD Type 2 produces `__START_AT` and `__END_AT` columns. A null end value identifies the current version.
- A full refresh can be expensive and may require source files to be available for replay. Understand the impact before using it in production.
- Gold materialized views are derived analytical datasets; incremental refresh depends on query support and pipeline capabilities.

## Learning roadmap

1. SDP fundamentals and declarative pipeline graph
2. Bronze ingestion with Auto Loader
3. Silver transformations and deduplication
4. Data quality expectations
5. CDC and SCD Type 1 / Type 2
6. Gold materialized views
7. Monitoring, event log, refresh and recovery
8. Performance optimization
9. Git-based deployment and Declarative Automation Bundles

## Disclaimer

This is an educational portfolio project using synthetic data. It is not an official banking system or a production-certified implementation. Adapt security, data retention, sequencing, schema contracts, monitoring, testing, and deployment controls to your organization's requirements.
