
from agents.salary_agent import verify_salary

customer_id = "031f58b0-3801-4907-8ca2-d9e60f952f60"

result = verify_salary(customer_id)

print("\nBANKFLOW AI - SALARY AGENT RESULT")
print("=" * 50)

print("Status:", result["status"])
print("Message:", result["message"])

if "salary_details" in result:
    print("\nSALARY DETAILS:")
    print(result["salary_details"])

    print("\nVALIDATION:")
    print(result["validation"])
