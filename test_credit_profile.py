
from agents.credit_risk_agent import assess_credit_risk

customer_id = "031f58b0-3801-4907-8ca2-d9e60f952f60"

result = assess_credit_risk(customer_id)

print("\nBANKFLOW AI - CREDIT RISK ASSESSMENT")
print("=" * 50)

for key, value in result.items():
    print(f"{key}: {value}")

print("=" * 50)
