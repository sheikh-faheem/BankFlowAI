
from utils.document_processor import (
    extract_document_text,
    extract_salary_slip_details
)

file_path = "data/documents/salary_slips/sample_salary_slip.txt"

# 1. Read salary slip
result = extract_document_text(file_path)

if not result["success"]:
    print("Document extraction failed:", result["error"])
    raise SystemExit

# 2. Extract salary information
salary_details = extract_salary_slip_details(
    result["extracted_text"]
)

# 3. Display results
print("\nBANKFLOW AI - SALARY SLIP EXTRACTION")
print("=" * 50)

for key, value in salary_details.items():
    print(f"{key}: {value}")

print("\nSALARY VALIDATION")
print("-" * 50)

if salary_details["salary_totals_match"]:
    print("SUCCESS: Salary calculations are consistent.")
else:
    print("WARNING: Salary calculations do not match.")

print("\nNET MONTHLY SALARY: ₹",
      salary_details["net_salary"])
