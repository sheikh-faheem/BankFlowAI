
from datetime import datetime, timezone
from uuid import uuid4

from google.cloud import bigquery
from utils.bigquery_client import get_bigquery_client


def fetch_mock_cibil_report(customer_id):
    """
    Simulates a credit bureau API response using synthetic
    credit-profile data stored in BigQuery.

    This service does not connect to the real CIBIL bureau.
    """

    client = get_bigquery_client()

    query = """
        SELECT
            credit_record_id,
            credit_score,
            credit_bureau,
            total_active_loans,
            outstanding_debt,
            payment_history,
            credit_utilization,
            last_checked,
            risk_category
        FROM
            `arcane-indexer-466106-h1.bankflow_db.credit_scores`
        WHERE
            customer_id = @customer_id
        ORDER BY
            last_checked DESC,
            created_at DESC
        LIMIT 1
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

    if row is None:
        return {
            "customer_id": customer_id,
            "status": "NOT_FOUND",
            "source": "MOCK_CIBIL_BUREAU",
            "is_simulated": True,
            "message": "No synthetic credit profile found.",
            "report": None
        }

    report = {
        "bureau_reference_id": (
            f"MOCK-CIBIL-{uuid4().hex[:10].upper()}"
        ),
        "credit_record_id": row.credit_record_id,
        "credit_score": (
            int(row.credit_score)
            if row.credit_score is not None
            else None
        ),
        "bureau": row.credit_bureau,
        "active_accounts": int(row.total_active_loans or 0),
        "outstanding_debt": (
            float(row.outstanding_debt)
            if row.outstanding_debt is not None
            else None
        ),
        "payment_history": row.payment_history,
        "credit_utilization": (
            float(row.credit_utilization)
            if row.credit_utilization is not None
            else None
        ),
        "risk_category": row.risk_category,
        "report_data_timestamp": (
            row.last_checked.isoformat()
            if row.last_checked is not None
            else None
        )
    }

    return {
        "customer_id": customer_id,
        "status": "SUCCESS",
        "source": "MOCK_CIBIL_BUREAU",
        "is_simulated": True,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "message": (
            "Synthetic credit bureau report generated successfully. "
            "No real CIBIL API was contacted."
        ),
        "report": report
    }
