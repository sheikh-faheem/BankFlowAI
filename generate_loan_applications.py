
import random
import uuid
from datetime import date, datetime, timedelta
from decimal import Decimal

from google.cloud import bigquery

PROJECT_ID = "arcane-indexer-466106-h1"
DATASET_ID = "bankflow_db"

client = bigquery.Client(project=PROJECT_ID)

# Fetch existing customer information
query = f"""
SELECT customer_id, annual_income
FROM `{PROJECT_ID}.{DATASET_ID}.customers`
"""

customers = list(client.query(query).result())

if not customers:
    raise Exception("No customers found. Generate customers first.")

random.seed(42)

loan_types = [
    "PERSONAL",
    "HOME",
    "EDUCATION",
    "VEHICLE",
    "BUSINESS"
]

employment_types = [
    "SALARIED",
    "SELF_EMPLOYED",
    "BUSINESS_OWNER"
]

application_statuses = [
    "PENDING",
    "UNDER_REVIEW",
    "APPROVED",
    "REJECTED"
]

risk_categories = [
    "LOW",
    "MEDIUM",
    "HIGH"
]

applications = []

for i in range(200):
    customer = random.choice(customers)

    annual_income = Decimal(str(customer.annual_income))

    # Generate a requested loan amount based on income
    requested_amount = Decimal(
        random.randint(50000, 1500000)
    ).quantize(Decimal("0.01"))

    credit_score = random.randint(300, 900)

    if credit_score >= 750:
        risk_category = "LOW"
    elif credit_score >= 650:
        risk_category = "MEDIUM"
    else:
        risk_category = "HIGH"

    application_date = (
        date.today() - timedelta(days=random.randint(0, 180))
    )

    application = {
        "application_id": str(uuid.uuid4()),
        "customer_id": customer.customer_id,
        "loan_type": random.choice(loan_types),
        "requested_amount": str(requested_amount),
        "loan_tenure_months": random.choice(
            [12, 24, 36, 48, 60, 84, 120]
        ),
        "annual_income": str(annual_income),
        "employment_type": random.choice(employment_types),
        "credit_score": credit_score,
        "application_date": application_date.isoformat(),
        "application_status": random.choice(application_statuses),
        "risk_category": risk_category,
        "created_at": datetime.utcnow().isoformat()
    }

    applications.append(application)

# Upload records using a BigQuery load job
table_id = f"{PROJECT_ID}.{DATASET_ID}.loan_applications"

job_config = bigquery.LoadJobConfig(
    write_disposition="WRITE_APPEND"
)

job = client.load_table_from_json(
    applications,
    table_id,
    job_config=job_config
)

job.result()

print(
    f"Successfully uploaded {len(applications)} loan applications!"
)
print("Loan application generation completed.")
