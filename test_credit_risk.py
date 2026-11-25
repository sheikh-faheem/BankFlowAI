
from agents.credit_risk_agent import assess_credit_risk

customer_id = "8cc514dc-caed-4f44-b12b-444598d47bd3"

result = assess_credit_risk(customer_id)

print("\nCREDIT RISK ASSESSMENT")
print("-" * 40)

for key, value in result.items():
    print(f"{key}: {value}")
