
from agents.fraud_agent import assess_fraud_risk

customer_id = "0d9a17a5-d666-4290-b53c-48b7f01e403d"

result = assess_fraud_risk(customer_id)

print("\nFRAUD RISK ASSESSMENT")
print("-" * 45)

for key, value in result.items():
    print(f"{key}: {value}")
