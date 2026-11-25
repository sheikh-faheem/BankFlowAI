
import random
import uuid
from datetime import datetime, timedelta
from decimal import Decimal

from google.cloud import bigquery

PROJECT_ID = "arcane-indexer-466106-h1"
DATASET_ID = "bankflow_db"

client = bigquery.Client(project=PROJECT_ID)

# Fetch existing bank accounts
query = f"""
SELECT account_id
FROM `{PROJECT_ID}.{DATASET_ID}.accounts`
"""

account_ids = [
    row.account_id for row in client.query(query).result()
]

if not account_ids:
    raise Exception("No bank accounts found. Generate accounts first.")

random.seed(42)

transaction_types = [
    "DEPOSIT",
    "WITHDRAWAL",
    "TRANSFER",
    "PAYMENT"
]

payment_modes = [
    "UPI",
    "CARD",
    "NET_BANKING",
    "ATM",
    "NEFT",
    "IMPS"
]

merchants = [
    "Amazon",
    "Flipkart",
    "BigBasket",
    "Swiggy",
    "Zomato",
    "Reliance Retail",
    "Local Store",
    "Demo Merchant"
]

statuses = ["SUCCESS", "SUCCESS", "SUCCESS", "FAILED", "PENDING"]

transactions = []

for i in range(1000):
    transaction_date = datetime.utcnow() - timedelta(
        days=random.randint(0, 180),
        minutes=random.randint(0, 1440)
    )

    transaction = {
        "transaction_id": str(uuid.uuid4()),
        "account_id": random.choice(account_ids),
        "transaction_type": random.choice(transaction_types),
        "amount": str(
            Decimal(random.randint(100, 100000)).quantize(
                Decimal("0.01")
            )
        ),
        "transaction_date": transaction_date.isoformat(),
        "transaction_status": random.choice(statuses),
        "payment_mode": random.choice(payment_modes),
        "merchant_name": random.choice(merchants),
        "description": "Synthetic banking transaction",
        "created_at": datetime.utcnow().isoformat()
    }

    transactions.append(transaction)

# Upload using BigQuery load job
table_id = f"{PROJECT_ID}.{DATASET_ID}.transactions"

job_config = bigquery.LoadJobConfig(
    write_disposition="WRITE_APPEND"
)

job = client.load_table_from_json(
    transactions,
    table_id,
    job_config=job_config
)

job.result()

print(f"Successfully uploaded {len(transactions)} transactions!")
print("Transaction generation completed.")
