
import random
import uuid
from datetime import date, datetime, timedelta
from decimal import Decimal

from google.cloud import bigquery

PROJECT_ID = "arcane-indexer-466106-h1"
DATASET_ID = "bankflow_db"

client = bigquery.Client(project=PROJECT_ID)

# Fetch existing loans
query = f"""
SELECT
    loan_id,
    customer_id,
    emi_amount,
    loan_tenure_months,
    sanction_date
FROM `{PROJECT_ID}.{DATASET_ID}.loans`
"""

loans = list(client.query(query).result())

if not loans:
    raise Exception("No loans found. Generate loans first.")

random.seed(42)

payment_modes = [
    "UPI",
    "NEFT",
    "AUTO_DEBIT",
    "NET_BANKING"
]

repayments = []

for loan in loans:
    emi_amount = Decimal(str(loan.emi_amount))

    # Generate 12 scheduled EMIs per loan
    number_of_emis = min(
        12, int(loan.loan_tenure_months)
    )

    for emi_number in range(1, number_of_emis + 1):

        due_date = (
            loan.sanction_date
            + timedelta(days=30 * emi_number)
        )

        payment_status = random.choices(
            ["PAID", "LATE", "MISSED"],
            weights=[70, 20, 10],
            k=1
        )[0]

        if payment_status == "PAID":
            payment_date = due_date - timedelta(
                days=random.randint(0, 3)
            )
            amount_paid = emi_amount
            late_days = 0

        elif payment_status == "LATE":
            late_days = random.randint(1, 30)
            payment_date = due_date + timedelta(
                days=late_days
            )
            amount_paid = emi_amount

        else:
            payment_date = None
            amount_paid = Decimal("0.00")
            late_days = 0

        repayment = {
            "repayment_id": str(uuid.uuid4()),
            "loan_id": loan.loan_id,
            "customer_id": loan.customer_id,
            "emi_number": emi_number,
            "due_date": due_date.isoformat(),
            "payment_date": (
                payment_date.isoformat()
                if payment_date else None
            ),
            "emi_amount": str(emi_amount),
            "amount_paid": str(amount_paid),
            "payment_status": payment_status,
            "payment_mode": (
                random.choice(payment_modes)
                if payment_status != "MISSED"
                else None
            ),
            "late_payment_days": late_days,
            "created_at": datetime.utcnow().isoformat()
        }

        repayments.append(repayment)

# Upload using BigQuery load job
table_id = f"{PROJECT_ID}.{DATASET_ID}.repayments"

job_config = bigquery.LoadJobConfig(
    write_disposition="WRITE_APPEND"
)

job = client.load_table_from_json(
    repayments,
    table_id,
    job_config=job_config
)

job.result()

print(
    f"Successfully uploaded {len(repayments)} repayment records!"
)
print("Repayment generation completed.")
