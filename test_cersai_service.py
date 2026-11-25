
from services.mock_cersai_service import search_cersai_records

customer_id = "031f58b0-3801-4907-8ca2-d9e60f952f60"

result = search_cersai_records(
    customer_id=customer_id,
    applicant_name="Arjun Sharma",
    asset_type="PERSONAL_LOAN"
)

print("\nMOCK CERSAI REGISTRY RESULT")
print("=" * 60)

for key, value in result.items():
    print(f"{key}: {value}")
