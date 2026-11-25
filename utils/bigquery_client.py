
from google.cloud import bigquery
from google.oauth2 import service_account
from uuid import uuid4
from datetime import datetime, timezone
import json
import streamlit as st


PROJECT_ID = "arcane-indexer-466106-h1"
DATASET_ID = "bankflow_db"


# =========================================================
# 1. BIGQUERY CLIENT
# =========================================================

def get_bigquery_client():
    """Create a BigQuery client for local or cloud deployment."""

    # Try Streamlit Cloud secrets first
    try:
        credentials_info = st.secrets["gcp_service_account"]
    except Exception:
        credentials_info = None

    if credentials_info:
        credentials = service_account.Credentials.from_service_account_info(
            dict(credentials_info)
        )

        return bigquery.Client(
            project=PROJECT_ID,
            credentials=credentials
        )

    # Local development: use Google Cloud ADC
    return bigquery.Client(project=PROJECT_ID)


# =========================================================
# 2. GENERAL QUERY EXECUTION
# =========================================================

def run_query(query):
    """Execute a BigQuery SQL query."""

    client = get_bigquery_client()
    query_job = client.query(query)

    return query_job.result()


# =========================================================
# 3. GET INDIVIDUAL CUSTOMER DETAILS
# =========================================================

def get_customer_details(customer_id):
    """Fetch complete customer details using a parameterized query."""

    query = f"""
        SELECT
            customer_id,
            first_name,
            last_name,
            email,
            phone,
            date_of_birth,
            city,
            state,
            occupation,
            annual_income,
            kyc_status
        FROM `{PROJECT_ID}.{DATASET_ID}.customers`
        WHERE customer_id = @customer_id
        LIMIT 1
    """

    client = get_bigquery_client()

    job_config = bigquery.QueryJobConfig(
        query_parameters=[
            bigquery.ScalarQueryParameter(
                "customer_id",
                "STRING",
                customer_id
            )
        ]
    )

    results = client.query(
        query,
        job_config=job_config
    ).result()

    for row in results:
        return dict(row)

    return None


# =========================================================
# 4. GET ALL CUSTOMERS
# =========================================================

def get_all_customers():
    """
    Retrieve all customers for the applicant selection dropdown.

    Returns individual name fields as well as applicant_name,
    along with the complete applicant information.
    """

    query = f"""
        SELECT
            customer_id,
            first_name,
            last_name,
            CONCAT(
                COALESCE(first_name, ''),
                ' ',
                COALESCE(last_name, '')
            ) AS applicant_name,
            email,
            phone,
            date_of_birth,
            city,
            state,
            occupation,
            annual_income,
            kyc_status
        FROM `{PROJECT_ID}.{DATASET_ID}.customers`
        ORDER BY first_name, last_name
    """

    results = get_bigquery_client().query(query).result()

    return [
        dict(row)
        for row in results
    ]


# =========================================================
# 5. SAVE CREDIT OFFICER DECISION
# =========================================================

def save_officer_decision(record):
    """
    Save a credit officer's decision to BigQuery.
    Uses a load job with WRITE_APPEND.
    """

    client = get_bigquery_client()

    table_id = (
        f"{PROJECT_ID}.{DATASET_ID}.officer_decisions"
    )

    decision_record = {
        "decision_id": str(uuid4()),
        "customer_id": record["customer_id"],
        "applicant_name": record["applicant_name"],
        "requested_amount": str(record["requested_amount"]),
        "loan_tenure": int(record["loan_tenure"]),
        "ai_recommendation": record["ai_recommendation"],
        "officer_name": record["officer_name"],
        "officer_decision": record["officer_decision"],
        "officer_comments": record["officer_comments"],
        "decision_timestamp": datetime.now(
            timezone.utc
        ).isoformat()
    }

    job_config = bigquery.LoadJobConfig(
        write_disposition=bigquery.WriteDisposition.WRITE_APPEND
    )

    load_job = client.load_table_from_json(
        [decision_record],
        table_id,
        job_config=job_config
    )

    load_job.result()

    return decision_record["decision_id"]


# =========================================================
# 6. GET CREDIT OFFICER DECISION HISTORY
# =========================================================

def get_officer_decision_history(customer_id=None):
    """Retrieve previously recorded officer decisions."""

    query = f"""
        SELECT
            decision_id,
            customer_id,
            applicant_name,
            requested_amount,
            loan_tenure,
            ai_recommendation,
            officer_name,
            officer_decision,
            officer_comments,
            decision_timestamp
        FROM `{PROJECT_ID}.{DATASET_ID}.officer_decisions`
    """

    query_parameters = []

    if customer_id:
        query += " WHERE customer_id = @customer_id"

        query_parameters.append(
            bigquery.ScalarQueryParameter(
                "customer_id",
                "STRING",
                customer_id
            )
        )

    query += " ORDER BY decision_timestamp DESC"

    job_config = bigquery.QueryJobConfig(
        query_parameters=query_parameters
    )

    results = get_bigquery_client().query(
        query,
        job_config=job_config
    ).result()

    return [
        dict(row)
        for row in results
    ]


# =========================================================
# 7. SAVE AI ASSESSMENT RESULT
# =========================================================

def save_assessment_result(record):
    """
    Save the complete AI assessment result to BigQuery.
    """

    client = get_bigquery_client()

    table_id = (
        f"{PROJECT_ID}.{DATASET_ID}.assessment_results"
    )

    assessment_record = {
        "assessment_id": str(uuid4()),
        "customer_id": record["customer_id"],
        "applicant_name": record["applicant_name"],
        "requested_amount": str(record["requested_amount"]),
        "loan_tenure": int(record["loan_tenure"]),
        "ai_recommendation": record["ai_recommendation"],
        "assessment_payload": json.dumps(
            record["assessment_payload"],
            default=str
        ),
        "assessment_timestamp": datetime.now(
            timezone.utc
        ).isoformat()
    }

    job_config = bigquery.LoadJobConfig(
        write_disposition=bigquery.WriteDisposition.WRITE_APPEND
    )

    load_job = client.load_table_from_json(
        [assessment_record],
        table_id,
        job_config=job_config
    )

    load_job.result()

    return assessment_record["assessment_id"]


# =========================================================
# 8. GET LATEST ASSESSMENT
# =========================================================

def get_latest_assessment(customer_id):
    """
    Retrieve the latest saved assessment for a customer.
    """

    query = f"""
        SELECT
            assessment_id,
            customer_id,
            applicant_name,
            requested_amount,
            loan_tenure,
            ai_recommendation,
            assessment_payload,
            assessment_timestamp
        FROM `{PROJECT_ID}.{DATASET_ID}.assessment_results`
        WHERE customer_id = @customer_id
        ORDER BY assessment_timestamp DESC
        LIMIT 1
    """

    job_config = bigquery.QueryJobConfig(
        query_parameters=[
            bigquery.ScalarQueryParameter(
                "customer_id",
                "STRING",
                customer_id
            )
        ]
    )

    results = get_bigquery_client().query(
        query,
        job_config=job_config
    ).result()

    for row in results:
        result = dict(row)

        result["assessment_payload"] = json.loads(
            result["assessment_payload"]
        )

        return result

    return None
