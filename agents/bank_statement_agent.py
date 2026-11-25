
import json
from pathlib import Path

from utils.document_processor import (
    extract_document_text,
    extract_bank_statement_details,
    analyze_monthly_cash_flow
)

from utils.bigquery_client import get_customer_details


# Project root directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Document mapping
MAPPING_PATH = PROJECT_ROOT / "data" / "document_mapping.json"


def analyze_bank_statement(customer_id):

    # 1. Retrieve customer information
    customer = get_customer_details(customer_id)

    if not customer:
        return {
            "customer_id": customer_id,
            "status": "CUSTOMER_NOT_FOUND",
            "message": "Customer not found in the database."
        }

    # 2. Load document mapping
    try:

        with open(
            MAPPING_PATH,
            "r",
            encoding="utf-8"
        ) as file:

            document_mapping = json.load(file)

    except (FileNotFoundError, json.JSONDecodeError, OSError) as error:

        return {
            "customer_id": customer_id,
            "status": "MAPPING_ERROR",
            "message": f"Unable to load document mapping: {error}"
        }

    # 3. Find the selected customer's statement
    customer_mapping = document_mapping.get(
        customer_id,
        {}
    )

    document_path = customer_mapping.get(
        "documents", {}
    ).get("BANK_STATEMENT")

    if not document_path:

        return {
            "customer_id": customer_id,
            "status": "DOCUMENT_NOT_FOUND",
            "message": (
                "No bank statement is mapped to this applicant."
            )
        }

    # 4. Resolve document path
    full_document_path = PROJECT_ROOT / document_path

    if not full_document_path.is_file():

        return {
            "customer_id": customer_id,
            "status": "DOCUMENT_NOT_FOUND",
            "message": "Bank statement file does not exist."
        }

    # 5. Extract document text
    document = extract_document_text(
        str(full_document_path)
    )

    if not document.get("success"):

        return {
            "customer_id": customer_id,
            "status": "DOCUMENT_ERROR",
            "message": document.get(
                "error",
                "Unable to process bank statement."
            )
        }

    extracted_text = document.get(
        "extracted_text",
        ""
    )

    if not isinstance(extracted_text, str) or not extracted_text.strip():

        return {
            "customer_id": customer_id,
            "status": "DOCUMENT_ERROR",
            "message": "Bank statement contains no readable text."
        }

    # 6. Extract transaction information
    statement = extract_bank_statement_details(
        extracted_text
    )

    # 7. Validate account holder identity
    registered_name = (
        f"{customer['first_name']} {customer['last_name']}"
    ).strip().lower()

    statement_name = (
        statement.get("account_holder") or ""
    ).strip().lower()

    identity_match = (
        registered_name == statement_name
    )

    # 8. Validate statement totals
    transaction_totals_match = statement.get(
        "transaction_totals_match",
        False
    )

    balance_matches = statement.get(
        "balance_matches",
        False
    )

    statement_valid = (
        transaction_totals_match
        and balance_matches
    )

    # 9. Analyze monthly cash flow
    cash_flow = analyze_monthly_cash_flow(
        statement
    )

    # 10. Determine document status
    if not identity_match or not statement_valid:

        status = "MANUAL_REVIEW"

    else:

        status = "VERIFIED"

    # 11. Generate observations
    observations = []

    if not identity_match:

        observations.append(
            "Bank statement account holder does not match customer profile."
        )

    if not transaction_totals_match:

        observations.append(
            "Transaction totals do not match declared statement totals."
        )

    if not balance_matches:

        observations.append(
            "Closing balance does not reconcile with transactions."
        )

    observations.extend(
        cash_flow.get("observations", [])
    )

    # 12. Return complete assessment
    return {

        "customer_id": customer_id,

        "status": status,

        "identity_match": identity_match,

        "statement_valid": statement_valid,

        "statement_details": statement,

        "cash_flow": cash_flow,

        "observations": observations,

        "message": "Bank statement analysis completed."

    }
