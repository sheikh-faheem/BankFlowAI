
from google.cloud import bigquery
from datetime import datetime, timezone
import random

client = bigquery.Client(
    project="arcane-indexer-466106-h1"
)

# Fetch real transactions with their linked account and customer IDs
query = """
SELECT
    t.transaction_id,
    t.account_id,
    a.customer_id,
    t.amount,
    t.transaction_type,
    t.transaction_date,
    t.transaction_status
FROM `arcane-indexer-466106-h1.bankflow_db.transactions` t
JOIN `arcane-indexer-466106-h1.bankflow_db.accounts` a
ON t.account_id = a.account_id
"""

transactions = list(client.query(query).result())

if not transactions:
    raise Exception("No transactions found. Generate transactions first.")

alerts = []

alert_types = [
    "UNUSUAL_TRANSACTION_AMOUNT",
    "SUSPICIOUS_TRANSACTION_PATTERN",
    "HIGH_FREQUENCY_TRANSACTIONS",
    "FAILED_TRANSACTION_PATTERN"
]

descriptions = {
    "UNUSUAL_TRANSACTION_AMOUNT":
        "Transaction amount exceeded the configured demo threshold.",
    "SUSPICIOUS_TRANSACTION_PATTERN":
        "Transaction was selected for review due to a suspicious demo pattern.",
    "HIGH_FREQUENCY_TRANSACTIONS":
        "Account activity was selected for unusual transaction frequency review.",
    "FAILED_TRANSACTION_PATTERN":
        "Failed transaction was selected for further investigation."
}

for i in range(60):
    transaction = random.choice(transactions)

    # Assign a demo alert type and risk score
    alert_type = random.choice(alert_types)
    risk_score = round(random.uniform(35, 99), 2)

    if risk_score >= 85:
        severity = "CRITICAL"
    elif risk_score >= 70:
        severity = "HIGH"
    elif risk_score >= 50:
        severity = "MEDIUM"
    else:
        severity = "LOW"

    investigation_status = random.choices(
        ["OPEN", "UNDER_REVIEW", "RESOLVED"],
        weights=[40, 35, 25]
    )[0]

    detected_at = datetime.now(timezone.utc)

    resolved_at = (
        detected_at
        if investigation_status == "RESOLVED"
        else None
    )

    alerts.append({
        "alert_id": f"FRAUD-{i + 1:05d}",
        "customer_id": transaction.customer_id,
        "account_id": transaction.account_id,
        "transaction_id": transaction.transaction_id,
        "alert_type": alert_type,
        "risk_score": risk_score,
        "severity": severity,
        "alert_description": descriptions[alert_type],
        "detection_method": "RULE_BASED_DEMO",
        "investigation_status": investigation_status,
        "detected_at": detected_at.isoformat(),
        "resolved_at": (
            resolved_at.isoformat() if resolved_at else None
        )
    })

# Upload using a BigQuery load job (Sandbox compatible)
table_id = "arcane-indexer-466106-h1.bankflow_db.fraud_alerts"

job_config = bigquery.LoadJobConfig(
    write_disposition="WRITE_APPEND"
)

job = client.load_table_from_json(
    alerts,
    table_id,
    job_config=job_config
)

job.result()

print(f"Successfully uploaded {len(alerts)} fraud alerts!")
print("Fraud alert generation completed.")
