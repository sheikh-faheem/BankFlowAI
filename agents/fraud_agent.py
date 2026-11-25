
from google.cloud import bigquery
from utils.bigquery_client import get_bigquery_client


def assess_fraud_risk(customer_id):

    client = get_bigquery_client()

    # 1. Retrieve fraud alerts for the selected customer
    query = """
    SELECT
        COUNT(*) AS total_alerts,

        AVG(risk_score) AS average_risk_score,

        COUNTIF(severity = 'HIGH') AS high_alerts,

        COUNTIF(severity = 'CRITICAL') AS critical_alerts,

        COUNTIF(investigation_status = 'OPEN') AS open_alerts,

        COUNTIF(investigation_status = 'UNDER_REVIEW')
            AS under_review_alerts,

        COUNTIF(investigation_status = 'RESOLVED')
            AS resolved_alerts,

        COUNTIF(risk_score IS NULL) AS missing_risk_scores

    FROM `arcane-indexer-466106-h1.bankflow_db.fraud_alerts`

    WHERE customer_id = @customer_id
    """

    job_config = bigquery.QueryJobConfig(
        query_parameters=[
            bigquery.ScalarQueryParameter(
                "customer_id", "STRING", customer_id
            )
        ]
    )

    results = client.query(
        query,
        job_config=job_config
    ).result()

    row = next(iter(results), None)

    # 2. Handle missing fraud records
    if row is None or not row.total_alerts:

        return {
            "customer_id": customer_id,
            "fraud_status": "NO_ALERTS_FOUND",
            "total_alerts": 0,
            "risk_reasons": [],
            "message": "No fraud alerts found for this customer."
        }

    # 3. Extract fraud metrics
    total = int(row.total_alerts or 0)

    high = int(row.high_alerts or 0)

    critical = int(row.critical_alerts or 0)

    open_alerts = int(row.open_alerts or 0)

    under_review = int(row.under_review_alerts or 0)

    resolved = int(row.resolved_alerts or 0)

    missing_scores = int(row.missing_risk_scores or 0)

    average_score = (
        float(row.average_risk_score)
        if row.average_risk_score is not None
        else None
    )

    # 4. Generate explainable risk reasons
    reasons = []

    if critical > 0:
        reasons.append(
            "Critical-severity fraud alerts detected."
        )

    if high > 0:
        reasons.append(
            "High-severity fraud alerts detected."
        )

    if open_alerts > 0:
        reasons.append(
            "Unresolved fraud investigations exist."
        )

    if under_review > 0:
        reasons.append(
            "Fraud alerts are currently under investigation."
        )

    if missing_scores > 0:
        reasons.append(
            "Some fraud alerts have missing risk scores."
        )

    # 5. Apply configurable demo fraud rules
    if critical > 0 or (
        average_score is not None and average_score >= 80
    ):

        fraud_status = "HIGH_RISK"

    elif (
        high > 0
        or open_alerts > 0
        or under_review > 0
        or (
            average_score is not None
            and average_score >= 50
        )
    ):

        fraud_status = "MEDIUM_RISK"

    elif average_score is None:

        fraud_status = "MANUAL_REVIEW"

        reasons.append(
            "Fraud risk score is unavailable; manual review is required."
        )

    else:

        fraud_status = "LOW_RISK"

    # 6. Add a default explanation when no indicators exist
    if not reasons:

        reasons.append(
            "No major fraud indicators found under configured demo rules."
        )

    # 7. Return complete fraud assessment
    return {

        "customer_id": customer_id,

        "total_alerts": total,

        "average_risk_score": (
            round(average_score, 2)
            if average_score is not None
            else None
        ),

        "high_alerts": high,

        "critical_alerts": critical,

        "open_alerts": open_alerts,

        "under_review_alerts": under_review,

        "resolved_alerts": resolved,

        "missing_risk_scores": missing_scores,

        "fraud_status": fraud_status,

        "risk_reasons": reasons,

        "message": (
            "Fraud alert assessment completed. "
            "Findings require appropriate human review."
        )
    }
