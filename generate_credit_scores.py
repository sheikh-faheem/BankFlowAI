
import random
import uuid
from datetime import date, datetime, timedelta
from decimal import Decimal

from google.cloud import bigquery

PROJECT_ID = "arcane-indexer-466106-h1"
DATASET_ID = "bankflow_db"

client = bigquery.Client(project=PROJECT_ID)

# Fetch existing customers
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

credit_records = []

for i in range(150):
    credit_score = random.randint(300, 900)
    active_loans = random.randint(0, 5)

    outstanding_debt = Decimal(
        random.randint(0, 1500000)
    ).quantize(Decimal("0.01"))

    credit_utilization = Decimal(
        random.randint(0, 100)
    ).quantize(Decimal("0.01"))

    if credit_score >= 750:
        risk_category = "LOW"
    elif credit_score >= 650:
        risk_category = "MEDIUM"
    else:
        risk_category = "HIGH"

    record = {
        "credit_record_id": str(uuid.uuid4()),
        "customer_id": random.choice(customer_ids),
        "credit_score": credit_score,
        "credit_bureau": random.choice(
            ["CIBIL", "Experian", "Equifax", "CRIF"]
        ),
        "total_active_loans": active_loans,
        "outstanding_debt": str(outstanding_debt),
        "payment_history": random.choice(
            ["EXCELLENT", "GOOD", "AVERAGE", "POOR"]
        ),
        "credit_utilization": str(credit_utilization),
        "last_checked": (
            date.today() - timedelta(days=random.randint(0, 90))
        ).isoformat(),
        "risk_category": risk_category,
        "created_at": datetime.utcnow().isoformat()
    }

    credit_records.append(record)

# Upload using BigQuery load job
table_id = f"{PROJECT_ID}.{DATASET_ID}.credit_scores"

job_config = bigquery.LoadJobConfig(
    write_disposition="WRITE_APPEND"
)

job = client.load_table_from_json(
    credit_records,
    table_id,
    job_config=job_config
)

job.result()

print(f"Successfully uploaded {len(credit_records)} credit records!")
print("Credit score generation completed.")
