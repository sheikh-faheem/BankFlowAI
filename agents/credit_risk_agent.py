
from google.cloud import bigquery

from utils.bigquery_client import get_bigquery_client
from services.mock_cibil_service import fetch_mock_cibil_report


def assess_credit_risk(customer_id):

    # 1. Fetch simulated credit bureau report
    cibil_response = fetch_mock_cibil_report(customer_id)

    if cibil_response["status"] != "SUCCESS":
        return {
            "customer_id": customer_id,
            "risk_level": "NOT_AVAILABLE",
            "risk_reasons": [],
            "cibil_source": cibil_response["source"],
            "is_simulated": True,
            "message": cibil_response["message"]
        }

    report = cibil_response["report"]

    # 2. Fetch applicant's annual income from BigQuery
    client = get_bigquery_client()

    query = """
        SELECT annual_income
        FROM
            `arcane-indexer-466106-h1.bankflow_db.customers_demo`
        WHERE customer_id = @customer_id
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

    customer = next(iter(results), None)

    if customer is None:
        return {
            "customer_id": customer_id,
            "risk_level": "NOT_AVAILABLE",
            "risk_reasons": ["Customer income record not found"],
            "cibil_reference_id": report["bureau_reference_id"],
            "cibil_source": cibil_response["source"],
            "is_simulated": True,
            "message": "Customer information is unavailable."
        }

    # 3. Extract credit and financial information
    credit_score = report["credit_score"]
    active_loans = report["active_accounts"]
    outstanding_debt = report["outstanding_debt"]
    utilization = report["credit_utilization"]
    payment_history = report["payment_history"]
    annual_income = (
        float(customer.annual_income)
        if customer.annual_income is not None
        else 0
    )

    # 4. Validate essential information
    missing_fields = []

    if credit_score is None:
        missing_fields.append("Credit score")

    if outstanding_debt is None:
        missing_fields.append("Outstanding debt")

    if utilization is None:
        missing_fields.append("Credit utilization")

    if annual_income <= 0:
        missing_fields.append("Valid annual income")

    if missing_fields:
        return {
            "customer_id": customer_id,
            "credit_score": credit_score,
            "active_loans": active_loans,
            "outstanding_debt": outstanding_debt,
            "annual_income": annual_income,
            "credit_utilization": utilization,
            "payment_history": payment_history,
            "risk_level": "NOT_AVAILABLE",
            "risk_reasons": [
                f"Missing or invalid information: {', '.join(missing_fields)}"
            ],
            "cibil_reference_id": report["bureau_reference_id"],
            "cibil_source": cibil_response["source"],
            "is_simulated": True,
            "message": "Manual credit review is recommended."
        }

    # 5. Calculate debt-to-income ratio
    debt_to_income = outstanding_debt / annual_income

    # 6. Apply explainable credit risk rules
    risk_reasons = []

    if credit_score < 600:
        risk_reasons.append("Low credit score")

    if debt_to_income > 0.50:
        risk_reasons.append(
            "High outstanding debt compared with annual income"
        )

    if utilization > 80:
        risk_reasons.append("High credit utilization")

    if active_loans >= 4:
        risk_reasons.append("Multiple active loans")

    # 7. Determine overall credit risk
    if (
        credit_score < 600
        or debt_to_income > 0.50
        or utilization > 80
        or active_loans >= 4
    ):
        risk_level = "HIGH"

    elif (
        credit_score < 700
        or debt_to_income > 0.30
        or utilization > 50
        or active_loans >= 2
    ):
        risk_level = "MEDIUM"

    else:
        risk_level = "LOW"

    # 8. Generate explanation
    if not risk_reasons:

        if risk_level == "MEDIUM":

            if credit_score < 700:
                risk_reasons.append(
                    "Credit score is below the configured 700 threshold"
                )

            elif debt_to_income > 0.30:
                risk_reasons.append(
                    "Debt-to-income ratio exceeds the configured 30% threshold"
                )

            elif utilization > 50:
                risk_reasons.append(
                    "Credit utilization exceeds the configured 50% threshold"
                )

            elif active_loans >= 2:
                risk_reasons.append(
                    "Multiple active loans require additional assessment"
                )

        elif risk_level == "LOW":
            risk_reasons.append(
                "No major risk indicators found under demo rules"
            )

    # 9. Return complete credit risk assessment
    return {
        "customer_id": customer_id,
        "credit_score": credit_score,
        "active_loans": active_loans,
        "outstanding_debt": outstanding_debt,
        "annual_income": annual_income,
        "debt_to_income_ratio": round(debt_to_income, 2),
        "credit_utilization": utilization,
        "payment_history": payment_history,
        "risk_level": risk_level,
        "risk_reasons": risk_reasons,
        "cibil_reference_id": report["bureau_reference_id"],
        "cibil_bureau": report["bureau"],
        "cibil_source": cibil_response["source"],
        "is_simulated": True,
        "message": "Credit risk assessment completed using simulated bureau data."
    }
