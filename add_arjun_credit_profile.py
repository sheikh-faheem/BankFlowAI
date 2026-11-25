
import uuid
from datetime import date, datetime, timezone

from google.cloud import bigquery

PROJECT_ID = "arcane-indexer-466106-h1"
DATASET_ID = "bankflow_db"

client = bigquery.Client(project=PROJECT_ID)

customer_id = "031f58b0-3801-4907-8ca2-d9e60f952f60"

credit_record = [{
    "credit_record_id": str(uuid.uuid4()),
    "customer_id": customer_id,
    "credit_score": 680,
    "credit_bureau": "CIBIL",
    "total_active_loans": 1,
    "outstanding_debt": 180000,
    "payment_history": "GOOD",
    "credit_utilization": 45,
    "last_checked": date.today().isoformat(),
    "risk_category": "MEDIUM",
    "created_at": datetime.now(timezone.utc).isoformat()
}]

table_id = f"{PROJECT_ID}.{DATASET_ID}.credit_scores"

job_config = bigquery.LoadJobConfig(
    write_disposition="WRITE_APPEND"
)

job = client.load_table_from_json(
    credit_record,
    table_id,
    job_config=job_config
)

job.result()

print("Arjun's synthetic credit profile uploaded!")
print("Customer ID:", customer_id)
print("Credit Score: 680")
print("Outstanding Debt: ₹1,80,000")
print("Credit Utilization: 45%")
