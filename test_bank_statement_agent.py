
from agents.bank_statement_agent import analyze_bank_statement

customer_id = "031f58b0-3801-4907-8ca2-d9e60f952f60"

print("\nBANKFLOW AI - BANK STATEMENT AGENT")
print("=" * 55)

result = analyze_bank_statement(customer_id)

print("\nCUSTOMER ID:", result.get("customer_id"))
print("STATUS:", result["status"])
print("MESSAGE:", result["message"])

if result["status"] in ["VERIFIED", "MANUAL_REVIEW"]:

    print("\nIDENTITY VALIDATION")
    print("-" * 55)
    print("Identity Match:", result["identity_match"])

    print("\nSTATEMENT VALIDATION")
    print("-" * 55)
    print("Statement Valid:", result["statement_valid"])

    print("\nCASH FLOW ANALYSIS")
    print("-" * 55)

    cash_flow = result["cash_flow"]

    print("Salary Income:", cash_flow["salary_income"])
    print("Additional Income:", cash_flow["additional_income"])
    print("Total Income:", cash_flow["total_income"])
    print("Total Expenses:", cash_flow["total_expenses"])
    print("Net Cash Flow:", cash_flow["net_cash_flow"])
    print("Expense Ratio:", cash_flow["expense_ratio"])

    print("\nOBSERVATIONS")
    print("-" * 55)

    for observation in result["observations"]:
        print("-", observation)

else:
    print("\nERROR:", result["message"])
