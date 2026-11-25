
import random
import uuid
from datetime import datetime, timedelta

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

document_types = [
    "PAN",
    "AADHAAR",
    "PASSPORT",
    "DRIVING_LICENSE"
]

document_statuses = [
    "UPLOADED",
    "VERIFIED",
    "REJECTED",
    "PENDING"
]

verification_statuses = [
    "VERIFIED",
    "VERIFIED",
    "REJECTED",
    "PENDING"
]

rejection_reasons = [
    "Document image unclear",
    "Information mismatch",
    "Document expired",
    "Invalid document format"
]

kyc_records = []

for i in range(150):
    verification_status = random.choice(
        verification_statuses
    )

    if verification_status == "VERIFIED":
        document_status = "VERIFIED"
        rejection_reason = None

    elif verification_status == "REJECTED":
        document_status = "REJECTED"
        rejection_reason = random.choice(rejection_reasons)

    else:
        document_status = "UPLOADED"
        rejection_reason = None

    uploaded_at = datetime.utcnow() - timedelta(
        days=random.randint(0, 180)
    )

    record = {
        "document_id": str(uuid.uuid4()),
        "customer_id": random.choice(customer_ids),
        "document_type": random.choice(document_types),
        "document_reference": f"DEMO-KYC-{i + 1:05d}",
        "document_status": document_status,
        "verification_status": verification_status,
        "verification_date": (
            datetime.utcnow().isoformat()
            if verification_status in ["VERIFIED", "REJECTED"]
            else None
        ),
        "rejection_reason": rejection_reason,
        "uploaded_at": uploaded_at.isoformat()
    }

    kyc_records.append(record)

# Upload using BigQuery load job
table_id = f"{PROJECT_ID}.{DATASET_ID}.kyc_documents"

job_config = bigquery.LoadJobConfig(
    write_disposition="WRITE_APPEND"
)

job = client.load_table_from_json(
    kyc_records,
    table_id,
    job_config=job_config
)

job.result()

print(f"Successfully uploaded {len(kyc_records)} KYC documents!")
print("KYC document generation completed.")
