
from utils.document_processor import (
    extract_document_text,
    extract_bank_statement_details,
    analyze_monthly_cash_flow
)

file_path = "data/documents/bank_statements/sample_bank_statement.txt"

# 1. Read bank statement
document = extract_document_text(file_path)

if not document["success"]:
    print("Document error:", document["error"])
    raise SystemExit

# 2. Extract statement information
statement = extract_bank_statement_details(
    document["extracted_text"]
)

# 3. Display account information
print("\nBANKFLOW AI - BANK STATEMENT ANALYSIS")
print("=" * 55)

print("Bank:", statement["bank_name"])
print("Account Holder:", statement["account_holder"])
print("Account Number:", statement["account_number"])
print("Statement Period:", statement["statement_period"])

# 4. Display transaction summary
print("\nTRANSACTION SUMMARY")
print("-" * 55)

print("Total Transactions:", len(statement["transactions"]))
print("Credit Transactions:", statement["credit_transaction_count"])
print("Debit Transactions:", statement["debit_transaction_count"])

print("Opening Balance:", statement["opening_balance"])
print("Closing Balance:", statement["closing_balance"])

print("Declared Credits:", statement["total_credits"])
print("Calculated Credits:", statement["calculated_credits"])

print("Declared Debits:", statement["total_debits"])
print("Calculated Debits:", statement["calculated_debits"])

# 5. Display validation
print("\nSTATEMENT VALIDATION")
print("-" * 55)

print("Transaction Totals Match:",
      statement["transaction_totals_match"])

print("Balance Matches:",
      statement["balance_matches"])

# 6. Display transactions
print("\nTRANSACTIONS")
print("-" * 55)

for transaction in statement["transactions"]:
    print(
        transaction["date"],
        "|",
        transaction["description"],
        "|",
        transaction["type"],
        "|",
        transaction["amount"]
    )
# 7. Analyze monthly cash flow
cash_flow = analyze_monthly_cash_flow(statement)

print("\nMONTHLY CASH FLOW ANALYSIS")
print("-" * 55)

print("Salary Income:", cash_flow["salary_income"])
print("Additional Income:", cash_flow["additional_income"])
print("Total Income:", cash_flow["total_income"])

print("Total Expenses:", cash_flow["total_expenses"])
print("Essential Expenses:", cash_flow["essential_expenses"])
print("Discretionary Expenses:", cash_flow["discretionary_expenses"])

print("Net Cash Flow:", cash_flow["net_cash_flow"])
print("Expense Ratio:", cash_flow["expense_ratio"])

print("\nOBSERVATIONS")
for observation in cash_flow["observations"]:
    print("-", observation)