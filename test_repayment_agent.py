
from agents.repayment_agent import assess_repayment_history

customer_id = "031f58b0-3801-4907-8ca2-d9e60f952f60"

result = assess_repayment_history(customer_id)

print("\nUPDATED REPAYMENT ASSESSMENT")
print("=" * 60)

for key, value in result.items():
    print(f"{key}: {value}")
