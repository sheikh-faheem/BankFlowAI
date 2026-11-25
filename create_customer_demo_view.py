
from utils.bigquery_client import get_bigquery_client

client = get_bigquery_client()

query = """
CREATE OR REPLACE VIEW
`arcane-indexer-466106-h1.bankflow_db.customers_demo`
AS
SELECT
    * REPLACE (
        CASE
            WHEN customer_id =
                '031f58b0-3801-4907-8ca2-d9e60f952f60'
            THEN NUMERIC '720000'
            ELSE annual_income
        END AS annual_income
    )
FROM
    `arcane-indexer-466106-h1.bankflow_db.customers`
"""

job = client.query(query)
job.result()

print("Customer demo view created successfully!")
