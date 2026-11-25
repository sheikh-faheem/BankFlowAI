
from utils.document_processor import (
    extract_document_text,
    extract_bank_statement_details,
    analyze_monthly_cash_flow
)

file_path = "data/documents/bank_statements/sample_bank_statement.txt"

# 1. Read the bank statement
document = extract_document_text(file_path)

if not document["success"]:
    print("Document error:", document["error"])
    raise SystemExit

# 2. Extract transactions
statement = extract_bank_statement_details(
    document["extracted_text"]
)

# 3. Analyze cash flow
cash_flow = analyze_monthly_cash_flow(statement)

# 4. Display results
print("\nBANKFLOW AI - MONTHLY CASH FLOW ANALYSIS")
print("=" * 55)

print(f"Salary Income: ₹{cash_flow['salary_income']:,.2f}")
print(f"Additional Income: ₹{cash_flow['additional_income']:,.2f}")
print(f"Total Income: ₹{cash_flow['total_income']:,.2f}")

print("\nEXPENSE ANALYSIS")
print("-" * 55)

print(f"Essential Expenses: ₹{cash_flow['essential_expenses']:,.2f}")
print(f"Discretionary Expenses: ₹{cash_flow['discretionary_expenses']:,.2f}")
print(f"Total Expenses: ₹{cash_flow['total_expenses']:,.2f}")

print("\nCASH FLOW SUMMARY")
print("-" * 55)

print(f"Net Cash Flow: ₹{cash_flow['net_cash_flow']:,.2f}")
print(f"Expense Ratio: {cash_flow['expense_ratio']}%")
