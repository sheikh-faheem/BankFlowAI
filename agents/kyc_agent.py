
import json
from pathlib import Path

from google.cloud import bigquery

from utils.bigquery_client import (
    get_bigquery_client,
    get_customer_details
)

from utils.document_processor import (
    extract_document_text,
    extract_pan_details,
    validate_pan_details
)


# Project root directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent


def verify_kyc(customer_id):

    client = get_bigquery_client()

    # 1. Retrieve existing KYC document records
    query = """
    SELECT
        document_type,
        document_status,
        verification_status,
        rejection_reason,
        verification_date
    FROM `arcane-indexer-466106-h1.bankflow_db.kyc_documents`
    WHERE customer_id = @customer_id
    ORDER BY uploaded_at DESC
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

    results = client.query(
        query,
        job_config=job_config
    ).result()

    documents = []

    for row in results:
        documents.append({
            "document_type": row.document_type,
            "document_status": row.document_status,
            "verification_status": row.verification_status,
            "rejection_reason": row.rejection_reason,
            "verification_date": (
                row.verification_date.isoformat()
                if row.verification_date else None
            )
        })

    # 2. Determine existing document status
    if not documents:
        status = "NOT_FOUND"

    else:
        verification_statuses = [
            (doc["verification_status"] or "").upper()
            for doc in documents
        ]

        if all(
            s == "VERIFIED"
            for s in verification_statuses
        ):
            status = "VERIFIED"

        elif "PENDING" in verification_statuses:
            status = "PENDING_REVIEW"

        elif "VERIFIED" not in verification_statuses:
            status = "NOT_VERIFIED"

        else:
            status = "PARTIALLY_VERIFIED"

    # 3. Load customer-specific document mapping
    mapping_path = (
        PROJECT_ROOT / "data" / "document_mapping.json"
    )

    try:
        with open(
            mapping_path,
            "r",
            encoding="utf-8"
        ) as file:
            document_mapping = json.load(file)

    except (FileNotFoundError, json.JSONDecodeError) as error:
        document_mapping = {}
        mapping_error = str(error)
    else:
        mapping_error = None

    customer_mapping = document_mapping.get(
        customer_id, {}
    )

    pan_path = customer_mapping.get(
        "documents", {}
    ).get("PAN")

    pan_validation = None

    if mapping_error:
        pan_validation = {
            "status": "MAPPING_ERROR",
            "message": mapping_error
        }

    elif pan_path:

        full_pan_path = PROJECT_ROOT / pan_path

        pan_document = extract_document_text(
            str(full_pan_path)
        )

        if pan_document["success"]:

            pan_details = extract_pan_details(
                pan_document["extracted_text"]
            )

            customer_details = get_customer_details(
                customer_id
            )

            pan_validation = validate_pan_details(
                pan_details,
                customer_details
            )

        else:
            pan_validation = {
                "status": "DOCUMENT_PROCESSING_FAILED",
                "message": pan_document["error"]
            }

    else:
        pan_validation = {
            "status": "DOCUMENT_NOT_MAPPED",
            "message": "No PAN document is mapped to this customer."
        }

    # 4. Apply final KYC decision rules

    verification_statuses = [
        (doc["verification_status"] or "").upper()
        for doc in documents
    ]

    rejected_exists = "REJECTED" in verification_statuses
    pending_exists = "PENDING" in verification_statuses

    pan_status = pan_validation["status"]

    # Rule 1: Rejected documents require manual review
    if rejected_exists:
        status = "MANUAL_REVIEW"

    # Rule 2: Identity mismatches or processing errors
    elif pan_status in [
        "MISMATCH",
        "PARTIALLY_MATCHED",
        "CUSTOMER_NOT_FOUND",
        "MAPPING_ERROR",
        "DOCUMENT_PROCESSING_FAILED"
    ]:
        status = "MANUAL_REVIEW"

    # Rule 3: No KYC records found
    elif not documents:
        status = "NOT_FOUND"

    # Rule 4: Pending documents require further review
    elif pending_exists:
        status = "PENDING_REVIEW"

    # Rule 5: PAN and all available KYC records verified
    elif (
        all(s == "VERIFIED" for s in verification_statuses)
        and pan_status == "VERIFIED"
    ):
        status = "VERIFIED"

    # Rule 6: Missing or incomplete verification information
    else:
        status = "PENDING_REVIEW"


    # 5. Return complete KYC report
    return {
        "customer_id": customer_id,
        "kyc_status": status,

        "total_documents": len(documents),

        "verified_documents": sum(
            (d["verification_status"] or "").upper() == "VERIFIED"
            for d in documents
        ),

        "pending_documents": sum(
            (d["verification_status"] or "").upper() == "PENDING"
            for d in documents
        ),

        "rejected_documents": sum(
            (d["verification_status"] or "").upper() == "REJECTED"
            for d in documents
        ),

        "documents": documents,
        "pan_validation": pan_validation
    }
