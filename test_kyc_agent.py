
from agents.kyc_agent import verify_kyc

customer_id = "031f58b0-3801-4907-8ca2-d9e60f952f60"

result = verify_kyc(customer_id)

print("\nBANKFLOW AI - KYC VERIFICATION REPORT")
print("=" * 55)

print("Customer ID:", result["customer_id"])
print("KYC Status:", result["kyc_status"])
print("Total Documents:", result["total_documents"])
print("Verified Documents:", result["verified_documents"])
print("Pending Documents:", result["pending_documents"])
print("Rejected Documents:", result["rejected_documents"])

print("\nPAN VALIDATION")
print("-" * 55)

print("Status:", result["pan_validation"]["status"])
print("Details:", result["pan_validation"])
