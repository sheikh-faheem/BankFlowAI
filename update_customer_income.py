
from google.cloud import bigquery
from utils.bigquery_client import get_bigquery_client

customer_id = "031f58b0-3801-4907-8ca2-d9e60f952f60"

query = """
UPDATE `arcane-indexer-466106-h1.bankflow_db.customers`
SET annual_income = @annual_income
WHERE customer_id = @customer_id
"""

job_config = bigquery.QueryJobConfig(
    query_parameters=[
        bigquery.ScalarQueryParameter(
            "annual_income", "NUMERIC", 720000
        ),
        bigquery.ScalarQueryParameter(
            "customer_id", "STRING", customer_id
        )
    ]
)

client = get_bigquery_client()
job = client.query(query, job_config=job_config)
job.result()

print("Customer income update completed.")
print("Updated rows:", job.num_dml_affected_rows)
