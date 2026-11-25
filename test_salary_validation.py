
import json
from pathlib import Path

from utils.bigquery_client import get_customer_details

from utils.document_processor import (
    extract_document_text,
    extract_salary_slip_details,
    validate_salary_slip_details
)

customer_id = "031f58b0-3801-4907-8ca2-d9e60f952f60"

# Load customer-specific document mapping
project_root = Path(__file__).resolve().parent

with open(
    project_root / "data" / "document_mapping.json",
    "r",
    encoding="utf-8"
) as file:
    mapping = json.load(file)

salary_path = mapping[customer_id]["documents"]["SALARY_SLIP"]

# Extract salary slip
document = extract_document_text(
    str(project_root / salary_path)
)

if not document["success"]:
    print("Document processing failed:", document["error"])
    raise SystemExit

salary_details = extract_salary_slip_details(
    document["extracted_text"]
)

# Retrieve customer profile
customer_details = get_customer_details(customer_id)

# Validate employee identity
validation = validate_salary_slip_details(
    salary_details,
    customer_details
)

print("\nBANKFLOW AI - SALARY SLIP VERIFICATION")
print("=" * 55)

print("\nEXTRACTED SALARY DETAILS")
print(salary_details)

print("\nIDENTITY VALIDATION")
print(validation)
