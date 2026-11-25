
import random
import uuid
from datetime import date, datetime, timedelta
from decimal import Decimal

from google.cloud import bigquery

PROJECT_ID = "arcane-indexer-466106-h1"
DATASET_ID = "bankflow_db"

client = bigquery.Client(project=PROJECT_ID)

# Fetch existing customer IDs from BigQuery
query = f"""
SELECT customer_id
FROM `{PROJECT_ID}.{DATASET_ID}.customers`
"""

customer_ids = [
    row.customer_id for row in client.query(query).result()
]

if not customer_ids:
    raise Exception("No customers found. Generate customers first.")

random.seed(42)

account_types = ["SAVINGS", "CURRENT", "SALARY"]
account_statuses = ["ACTIVE", "ACTIVE", "ACTIVE", "DORMANT"]

branches = [
    "Mysuru Main Branch",
    "Bengaluru Central Branch",
    "Mangaluru Branch",
    "Udupi Branch",
    "Hyderabad Branch"
]

accounts = []

for i in range(120):
    opened_date = date.today() - timedelta(
        days=random.randint(30, 2000)
    )

    account = {
        "account_id": str(uuid.uuid4()),
        "customer_id": random.choice(customer_ids),
        "account_type": random.choice(account_types),
        "account_number": f"DEMO{i + 1:010d}",
        "account_status": random.choice(account_statuses),
        "branch_name": random.choice(branches),
        "ifsc_code": f"DEMO000{i % 10:03d}",
        "balance": str(
            Decimal(random.randint(1000, 500000)).quantize(
                Decimal("0.01")
            )
        ),
        "opened_date": opened_date.isoformat(),
        "created_at": datetime.utcnow().isoformat()
    }

    accounts.append(account)

# Upload using a BigQuery load job (Sandbox compatible)
table_id = f"{PROJECT_ID}.{DATASET_ID}.accounts"

job_config = bigquery.LoadJobConfig(
    write_disposition="WRITE_APPEND"
)

job = client.load_table_from_json(
    accounts,
    table_id,
    job_config=job_config
)

job.result()

print(f"Successfully uploaded {len(accounts)} bank accounts!")
print("Account generation completed.")
