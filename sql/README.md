# SQL implementation

The initial repository version contains the Python Lakeflow pipeline implementation.

A SQL version is planned to demonstrate equivalent pipeline definitions, including:

- Streaming tables and file ingestion with `read_files`
- Silver transformations and data quality constraints
- Materialized views for Gold aggregations
- Lakeflow AUTO CDC for customer SCD Type 1 and Type 2

SQL examples will be added after validating the syntax against the target Azure Databricks Lakeflow runtime.
