# Databricks resources

Configure the Lakeflow pipeline in the Databricks workspace or add a Declarative Automation Bundle configuration here.

Before deployment, set:

- Target Unity Catalog catalog and schema
- Pipeline source path Spark configurations:
  - `pipeline.source.transactions_path`
  - `pipeline.source.customer_changes_path`
- Storage access through Unity Catalog storage credentials and external locations when using ADLS Gen2

Do not commit workspace hostnames, personal access tokens, client secrets, storage keys, or other credentials.
