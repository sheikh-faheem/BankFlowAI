
from utils.bigquery_client import run_query
from agents.loan_orchestrator import assess_loan

from google.cloud import bigquery
from utils.bigquery_client import get_bigquery_client


# Customer ID for synthetic demo applicant
customer_id = "031f58b0-3801-4907-8ca2-d9e60f952f60"


# 1. Check credit profile in BigQuery
query = """
SELECT
    customer_id,
    credit_score,
    payment_history
FROM `arcane-indexer-466106-h1.bankflow_db.credit_scores`
WHERE customer_id = @customer_id
"""

client = get_bigquery_client()

job_config = bigquery.QueryJobConfig(
    query_parameters=[
        bigquery.ScalarQueryParameter(
            "customer_id",
            "STRING",
            customer_id
        )
    ]
)

print("\nCREDIT PROFILE FROM BIGQUERY")
print("=" * 55)

for row in client.query(query, job_config=job_config).result():
    print(dict(row))


# 2. Run complete loan assessment
print("\nBANKFLOW AI - COMPLETE LOAN ASSESSMENT")
print("=" * 55)

result = assess_loan(customer_id)


# 3. Customer information
print("\nCUSTOMER ID:")
print(result["customer_id"])


# 4. KYC assessment
print("\n1. KYC STATUS:")
print(result["kyc"].get("kyc_status"))

print("KYC DETAILS:")
print(result["kyc"])


# 5. Credit risk assessment
print("\n2. CREDIT RISK:")
print(result["credit_risk"].get("risk_level"))

print("CREDIT DETAILS:")
print(result["credit_risk"])


# 6. Repayment assessment
print("\n3. REPAYMENT STATUS:")
print(result["repayment"].get("repayment_status"))

print("REPAYMENT DETAILS:")
print(result["repayment"])


# 7. Fraud assessment
print("\n4. FRAUD STATUS:")
print(result["fraud"].get("fraud_status"))

print("FRAUD DETAILS:")
print(result["fraud"])


# 8. Salary verification
print("\n5. SALARY STATUS:")
print(result["salary"].get("status"))

print("SALARY DETAILS:")
print(result["salary"])


# 9. Bank statement assessment
print("\n6. BANK STATEMENT STATUS:")
print(result["bank_statement"].get("status"))

print("IDENTITY MATCH:")
print(result["bank_statement"].get("identity_match"))

print("STATEMENT VALID:")
print(result["bank_statement"].get("statement_valid"))

print("\nBANK STATEMENT CASH FLOW:")

cash_flow = result["bank_statement"].get("cash_flow", {})

print("Salary Income:", cash_flow.get("salary_income"))
print("Additional Income:", cash_flow.get("additional_income"))
print("Total Income:", cash_flow.get("total_income"))
print("Total Expenses:", cash_flow.get("total_expenses"))
print("Essential Expenses:", cash_flow.get("essential_expenses"))
print("Discretionary Expenses:", cash_flow.get("discretionary_expenses"))
print("Net Cash Flow:", cash_flow.get("net_cash_flow"))
print("Expense Ratio:", cash_flow.get("expense_ratio"))

print("\nBANK STATEMENT OBSERVATIONS:")

for observation in result["bank_statement"].get("observations", []):
    print("-", observation)


# 10. CERSAI registry assessment
print("\n7. CERSAI REGISTRY CHECK:")
print("Status:", result["cersai"].get("status"))
print("Source:", result["cersai"].get("source"))
print("Simulated:", result["cersai"].get("is_simulated"))
print("Risk Level:", result["cersai"].get("risk_level"))
print("Reference ID:", result["cersai"].get("reference_id"))

print("CERSAI DETAILS:")
print(result["cersai"])


# 11. Final loan decision
print("\n8. FINAL LOAN DECISION:")
print(result["final_decision"]["loan_decision"])

print("\nDECISION REASONS:")

for reason in result["final_decision"]["decision_reasons"]:
    print("-", reason)


# 12. Assessment completion
print("\n" + "=" * 55)
print("ASSESSMENT COMPLETED")
