
import json
import traceback
from pathlib import Path

from utils.bigquery_client import get_customer_details

from utils.document_processor import (
    extract_document_text,
    extract_salary_slip_details,
    validate_salary_slip_details
)


# Locate the project directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Document mapping file
MAPPING_PATH = PROJECT_ROOT / "data" / "document_mapping.json"


def verify_salary(customer_id):

    print("Starting salary verification...")

    try:

        # 1. Fetch customer details from BigQuery
        customer_details = get_customer_details(customer_id)

        if not customer_details:
            return {
                "customer_id": customer_id,
                "status": "CUSTOMER_NOT_FOUND",
                "message": "Customer record not found in BigQuery."
            }

        # 2. Load document mapping
        with open(MAPPING_PATH, "r", encoding="utf-8") as file:
            document_mapping = json.load(file)

        customer_mapping = document_mapping.get(customer_id)

        if not customer_mapping:
            return {
                "customer_id": customer_id,
                "status": "DOCUMENT_NOT_FOUND",
                "message": "No document mapping found for this customer."
            }

        # 3. Locate salary slip
        salary_path = customer_mapping.get(
            "documents", {}
        ).get("SALARY_SLIP")

        if not salary_path:
            return {
                "customer_id": customer_id,
                "status": "DOCUMENT_NOT_FOUND",
                "message": "Salary slip path is not available."
            }

        salary_file = PROJECT_ROOT / salary_path

        if not salary_file.exists():
            return {
                "customer_id": customer_id,
                "status": "DOCUMENT_NOT_FOUND",
                "message": "Salary slip file does not exist."
            }

        # 4. Extract document text
        document_result = extract_document_text(
            str(salary_file)
        )

        if not document_result.get("success"):
            return {
                "customer_id": customer_id,
                "status": "DOCUMENT_EXTRACTION_FAILED",
                "message": document_result.get(
                    "error",
                    "Unable to read salary slip."
                )
            }

        document_text = document_result.get(
            "extracted_text", ""
        )

        if not isinstance(document_text, str) or not document_text.strip():
            return {
                "customer_id": customer_id,
                "status": "DOCUMENT_EXTRACTION_FAILED",
                "message": "Salary slip contains no readable text."
            }

        # 5. Extract salary information
        salary_details = extract_salary_slip_details(
            document_text
        )

        # 6. Validate employee identity and salary calculations
        validation_result = validate_salary_slip_details(
            salary_details,
            customer_details
        )

        # 7. Return complete salary assessment
        return {
            "customer_id": customer_id,
            "status": validation_result["status"],
            "salary_details": salary_details,
            "validation": validation_result,
            "message": validation_result["message"]
        }

    except Exception as error:

        print("\nSALARY AGENT ERROR:")
        traceback.print_exc()

        return {
            "customer_id": customer_id,
            "status": "PROCESSING_ERROR",
            "message": str(error)
        }
