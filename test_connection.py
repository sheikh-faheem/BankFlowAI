
from utils.bigquery_client import run_query

query = """
SELECT
    COUNT(*) AS total_customers
FROM `arcane-indexer-466106-h1.bankflow_db.customers`
"""

try:
    results = run_query(query)

    for row in results:
        print("BigQuery connection successful!")
        print("Total customers:", row.total_customers)

except Exception as e:
    print("Connection failed!")
    print("Error:", e)
