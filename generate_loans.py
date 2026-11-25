
import uuid
import math
from datetime import date, datetime
from decimal import Decimal
from google.cloud import bigquery

PROJECT_ID = "arcane-indexer-466106-h1"
DATASET_ID = "bankflow_db"

client = bigquery.Client(project=PROJECT_ID)

# Fetch approved applications that do not already have a loan
query = f"""
SELECT
    a.application_id,
    a.customer_id,
    a.loan_type,
    a.requested_amount,
    a.loan_tenure_months,
    a.application_date
FROM `{PROJECT_ID}.{DATASET_ID}.loan_applications` a
LEFT JOIN `{PROJECT_ID}.{DATASET_ID}.loans` l
    ON a.application_id = l.application_id
WHERE a.application_status = 'APPROVED'
  AND l.application_id IS NULL
"""

applications = list(client.query(query).result())

if not applications:
    print("No new approved applications found.")
    raise SystemExit

loans = []

for app in applications:
    principal = Decimal(str(app.requested_amount))
    tenure = int(app.loan_tenure_months)

    # Annual interest rate varies by loan type
    interest_rates = {
        "PERSONAL": Decimal("12.0"),
        "HOME": Decimal("8.5"),
        "EDUCATION": Decimal("9.0"),
        "VEHICLE": Decimal("10.0"),
        "BUSINESS": Decimal("13.0")
    }

    annual_rate = interest_rates.get(
        app.loan_type, Decimal("12.0")
    )

    monthly_rate = float(annual_rate) / (12 * 100)

    # Calculate monthly EMI
    if monthly_rate == 0:
        emi = float(principal) / tenure
    else:
        emi = (
            float(principal)
            * monthly_rate
            * (1 + monthly_rate) ** tenure
            / ((1 + monthly_rate) ** tenure - 1)
        )

    emi_amount = Decimal(str(round(emi, 2)))

    loan = {
        "loan_id": str(uuid.uuid4()),
        "application_id": app.application_id,
        "customer_id": app.customer_id,
        "sanctioned_amount": str(principal),
        "interest_rate": str(annual_rate),
        "loan_tenure_months": tenure,
        "emi_amount": str(emi_amount),
        "sanction_date": date.today().isoformat(),
        "disbursement_status": "DISBURSED",
        "loan_status": "ACTIVE",
        "created_at": datetime.utcnow().isoformat()
    }

    loans.append(loan)

# Upload loan records into BigQuery
table_id = f"{PROJECT_ID}.{DATASET_ID}.loans"

job_config = bigquery.LoadJobConfig(
    write_disposition="WRITE_APPEND"
)

job = client.load_table_from_json(
    loans,
    table_id,
    job_config=job_config
)

job.result()

print(f"Successfully created {len(loans)} loan records!")
print("Loan generation completed.")
