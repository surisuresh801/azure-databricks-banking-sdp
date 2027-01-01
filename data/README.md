# Source data

This project expects synthetic JSON source files.

## Transactions

Place JSON files in the configured transactions folder. Expected fields:

- `transaction_id`
- `customer_id`
- `card_id`
- `amount`
- `merchant`
- `merchant_category`
- `transaction_status`
- `transaction_timestamp`

## Customer change events

Place JSON files in the configured customer changes folder. Expected fields:

- `customer_id`
- `customer_name`
- `city`
- `email`
- `branch_id`
- `operation` (INSERT, UPDATE, DELETE)
- `sequence_num`
- `updated_timestamp`

Use synthetic records only. Do not place actual banking or personal data in this repository.
