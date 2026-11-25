
from pathlib import Path
import re
from datetime import datetime


def extract_document_text(file_path):

    file_path = Path(file_path)

    if not file_path.exists():
        return {
            "success": False,
            "error": "Document not found."
        }

    try:
        text = file_path.read_text(encoding="utf-8")

        return {
            "success": True,
            "file_name": file_path.name,
            "extracted_text": text
        }

    except Exception as error:
        return {
            "success": False,
            "error": str(error)
        }



import re
from datetime import datetime


def extract_pan_details(text):

    # Extract applicant name
    name_match = re.search(
        r"(?im)^\s*Name\s*:\s*(.+?)\s*$",
        text
    )

    applicant_name = (
        name_match.group(1).strip()
        if name_match else None
    )

    # Extract PAN number
    pan_match = re.search(
        r"(?i)\bPAN\s*:\s*([A-Z]{5}[0-9]{4}[A-Z])\b",
        text
    )

    pan_number = (
        pan_match.group(1).upper()
        if pan_match else None
    )

    # Extract date of birth
    dob_match = re.search(
        r"(?im)^\s*Date\s+of\s+Birth\s*:\s*(\d{2}/\d{2}/\d{4})\s*$",
        text
    )

    date_of_birth = None

    if dob_match:
        try:
            parsed_date = datetime.strptime(
                dob_match.group(1),
                "%d/%m/%Y"
            )

            date_of_birth = parsed_date.strftime(
                "%Y-%m-%d"
            )

        except ValueError:
            date_of_birth = None

    return {
        "document_type": "PAN Card",
        "applicant_name": applicant_name,
        "pan_number": pan_number,
        "date_of_birth": date_of_birth
    }



def validate_pan_details(pan_details, customer_details):

    if not customer_details:
        return {
            "status": "CUSTOMER_NOT_FOUND",
            "name_match": False,
            "dob_match": False,
            "message": "Customer record not found in BigQuery."
        }

    registered_name = (
        f"{customer_details['first_name']} "
        f"{customer_details['last_name']}"
    ).strip().lower()

    document_name = (
        pan_details.get("applicant_name") or ""
    ).strip().lower()

    name_match = registered_name == document_name

    document_dob = pan_details.get("date_of_birth")
    customer_dob = customer_details.get("date_of_birth")

    dob_match = False

    if document_dob and customer_dob:
        try:
            # PAN extractor returns YYYY-MM-DD
            extracted_dob = datetime.strptime(
                document_dob, "%Y-%m-%d"
            ).date()

            # BigQuery may return either date or datetime
            if isinstance(customer_dob, datetime):
                customer_dob = customer_dob.date()

            dob_match = extracted_dob == customer_dob

        except (ValueError, TypeError):
            dob_match = False

    if name_match and dob_match:
        status = "VERIFIED"
        message = "Name and date of birth match."

    elif not name_match and not dob_match:
        status = "MISMATCH"
        message = "Both applicant name and date of birth do not match."

    else:
        status = "PARTIALLY_MATCHED"
        message = "Some applicant details do not match."

    return {
        "status": status,
        "name_match": name_match,
        "dob_match": dob_match,
        "registered_name": registered_name,
        "document_name": document_name,
        "message": message
    }




def extract_salary_slip_details(text):

    details = {
        "employee_name": None,
        "employee_id": None,
        "employer_name": None,
        "salary_month": None,
        "basic_salary": 0.0,
        "hra": 0.0,
        "special_allowance": 0.0,
        "other_allowances": 0.0,
        "gross_salary": 0.0,
        "provident_fund": 0.0,
        "professional_tax": 0.0,
        "income_tax": 0.0,
        "total_deductions": 0.0,
        "net_salary": 0.0
    }

    def extract_text(pattern):
        match = re.search(
            pattern,
            text,
            re.IGNORECASE | re.MULTILINE
        )
        return match.group(1).strip() if match else None

    def extract_amount(pattern):
        match = re.search(
            pattern,
            text,
            re.IGNORECASE | re.MULTILINE
        )

        if match:
            return float(match.group(1).replace(",", ""))

        return 0.0

    # 1. Employee and employer information
    details["employer_name"] = extract_text(
        r"^\s*([A-Z][A-Z0-9 &.,'-]*(?:PVT\.?\s*LTD\.?|PRIVATE LIMITED))\s*$"
    )

    details["employee_name"] = extract_text(
        r"^\s*Employee\s+Name\s*:\s*(.+?)\s*$"
    )

    details["employee_id"] = extract_text(
        r"^\s*Employee\s+ID\s*:\s*(.+?)\s*$"
    )

    details["salary_month"] = extract_text(
        r"^\s*(?:Pay\s+Period|Salary\s+Month)\s*:\s*(.+?)\s*$"
    )

    # 2. Earnings
    details["basic_salary"] = extract_amount(
        r"Basic\s+Salary\s*:\s*([\d,]+(?:\.\d+)?)"
    )

    details["hra"] = extract_amount(
        r"House\s+Rent\s+Allowance\s*:\s*([\d,]+(?:\.\d+)?)"
    )

    details["special_allowance"] = extract_amount(
        r"Special\s+Allowance\s*:\s*([\d,]+(?:\.\d+)?)"
    )

    details["other_allowances"] = extract_amount(
        r"Other\s+Allowances?\s*:\s*([\d,]+(?:\.\d+)?)"
    )

    details["gross_salary"] = extract_amount(
        r"Gross\s+Salary\s*:\s*([\d,]+(?:\.\d+)?)"
    )

    # 3. Deductions
    details["provident_fund"] = extract_amount(
        r"Provident\s+Fund\s*:\s*([\d,]+(?:\.\d+)?)"
    )

    details["professional_tax"] = extract_amount(
        r"Professional\s+Tax\s*:\s*([\d,]+(?:\.\d+)?)"
    )

    details["income_tax"] = extract_amount(
        r"Income\s+Tax\s*:\s*([\d,]+(?:\.\d+)?)"
    )

    details["total_deductions"] = extract_amount(
        r"Total\s+Deductions\s*:\s*([\d,]+(?:\.\d+)?)"
    )

    details["net_salary"] = extract_amount(
        r"Net\s+Salary\s*:\s*([\d,]+(?:\.\d+)?)"
    )

    # 4. Independently calculate totals
    details["calculated_gross_salary"] = (
        details["basic_salary"]
        + details["hra"]
        + details["special_allowance"]
        + details["other_allowances"]
    )

    details["calculated_deductions"] = (
        details["provident_fund"]
        + details["professional_tax"]
        + details["income_tax"]
    )

    details["calculated_net_salary"] = (
        details["gross_salary"]
        - details["total_deductions"]
    )

    # 5. Validate arithmetic
    details["salary_totals_match"] = (
        abs(
            details["calculated_gross_salary"]
            - details["gross_salary"]
        ) < 0.01
        and abs(
            details["calculated_deductions"]
            - details["total_deductions"]
        ) < 0.01
        and abs(
            details["calculated_net_salary"]
            - details["net_salary"]
        ) < 0.01
    )

    return details


def validate_salary_slip_details(salary_details, customer_details):

    # Handle missing customer record
    if not customer_details:
        return {
            "status": "CUSTOMER_NOT_FOUND",
            "identity_status": "CUSTOMER_NOT_FOUND",
            "salary_calculation_status": "NOT_CHECKED",
            "name_match": False,
            "salary_totals_match": salary_details.get(
                "salary_totals_match", False
            ),
            "message": "Customer record not found in BigQuery."
        }

    # Get registered customer name
    registered_name = (
        f"{customer_details['first_name']} "
        f"{customer_details['last_name']}"
    )

    # Get employee name from salary slip
    employee_name = salary_details.get("employee_name") or ""

    # Normalize names before comparison
    registered_name = " ".join(registered_name.lower().split())
    employee_name = " ".join(employee_name.lower().split())

    # Identity verification
    name_match = registered_name == employee_name

    # Financial calculation verification
    salary_totals_match = salary_details.get(
        "salary_totals_match", False
    )

    identity_status = (
        "VERIFIED" if name_match else "MISMATCH"
    )

    salary_calculation_status = (
        "VERIFIED" if salary_totals_match else "MISMATCH"
    )

    # Overall verification
    if name_match and salary_totals_match:
        status = "VERIFIED"
        message = "Employee identity and salary calculations verified."

    elif not name_match and not salary_totals_match:
        status = "MANUAL_REVIEW"
        message = "Employee identity and salary calculations require review."

    elif not name_match:
        status = "MANUAL_REVIEW"
        message = "Employee name does not match customer record."

    else:
        status = "MANUAL_REVIEW"
        message = "Salary calculations do not match declared amounts."

    return {
        "status": status,
        "identity_status": identity_status,
        "salary_calculation_status": salary_calculation_status,
        "name_match": name_match,
        "salary_totals_match": salary_totals_match,
        "registered_name": registered_name,
        "employee_name": employee_name,
        "message": message
    }



def extract_bank_statement_details(text):

    details = {
        "bank_name": None,
        "account_holder": None,
        "account_number": None,
        "account_type": None,
        "statement_period": None,
        "opening_balance": 0.0,
        "closing_balance": 0.0,
        "total_credits": 0.0,
        "total_debits": 0.0,
        "transactions": []
    }

    def extract_text(pattern):
        match = re.search(pattern, text, re.IGNORECASE | re.MULTILINE)
        return match.group(1).strip() if match else None

    def extract_amount(pattern):
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            return float(match.group(1).replace(",", ""))
        return 0.0

    # 1. Extract account information
    details["bank_name"] = extract_text(
        r"^\s*(.+?)\s*$"
    )

    details["account_holder"] = extract_text(
        r"Account Holder:\s*(.+)"
    )

    details["account_number"] = extract_text(
        r"Account Number:\s*(.+)"
    )

    details["account_type"] = extract_text(
        r"Account Type:\s*(.+)"
    )

    details["statement_period"] = extract_text(
        r"Statement Period:\s*(.+)"
    )

    # 2. Extract balances and declared totals
    amount_pattern = r"([\d,]+(?:\.\d{1,2})?)"

    details["opening_balance"] = extract_amount(
        rf"Opening Balance:\s*{amount_pattern}"
    )

    details["closing_balance"] = extract_amount(
        rf"Closing Balance:\s*{amount_pattern}"
    )

    details["total_credits"] = extract_amount(
        rf"Total Credits:\s*{amount_pattern}"
    )

    details["total_debits"] = extract_amount(
        rf"Total Debits:\s*{amount_pattern}"
    )

    # 3. Extract pipe-separated transaction records
    transaction_pattern = re.compile(
        r"^\s*(\d{2}-\d{2}-\d{4})\s*\|\s*"
        r"(.+?)\s*\|\s*"
        r"([\d,]+(?:\.\d{1,2})?)\s*\|\s*"
        r"([\d,]+(?:\.\d{1,2})?)\s*$",
        re.MULTILINE
    )

    matches = transaction_pattern.findall(text)

    for match in matches:

        date, description, credit, debit = match

        credit = float(credit.replace(",", ""))
        debit = float(debit.replace(",", ""))

        if credit > 0:
            transaction_type = "CREDIT"
            amount = credit

        elif debit > 0:
            transaction_type = "DEBIT"
            amount = debit

        else:
            # Ignore zero-value rows such as opening balance
            continue

        details["transactions"].append({
            "date": date,
            "description": description.strip(),
            "type": transaction_type,
            "amount": amount
        })

    # 4. Calculate credits and debits
    details["calculated_credits"] = sum(
        t["amount"]
        for t in details["transactions"]
        if t["type"] == "CREDIT"
    )

    details["calculated_debits"] = sum(
        t["amount"]
        for t in details["transactions"]
        if t["type"] == "DEBIT"
    )

    # 5. Validate transaction totals
    details["transaction_totals_match"] = (
        abs(
            details["calculated_credits"]
            - details["total_credits"]
        ) < 0.01
        and abs(
            details["calculated_debits"]
            - details["total_debits"]
        ) < 0.01
    )

    # 6. Validate closing balance
    calculated_closing_balance = (
        details["opening_balance"]
        + details["calculated_credits"]
        - details["calculated_debits"]
    )

    details["calculated_closing_balance"] = (
        calculated_closing_balance
    )

    details["balance_matches"] = (
        abs(
            calculated_closing_balance
            - details["closing_balance"]
        ) < 0.01
    )

    # 7. Count transaction types
    details["credit_transaction_count"] = sum(
        t["type"] == "CREDIT"
        for t in details["transactions"]
    )

    details["debit_transaction_count"] = sum(
        t["type"] == "DEBIT"
        for t in details["transactions"]
    )

    return details


def analyze_monthly_cash_flow(statement):

    transactions = statement.get("transactions", [])

    # 1. Separate credit and debit transactions
    credit_transactions = [
        t for t in transactions
        if t.get("type") == "CREDIT"
    ]

    debit_transactions = [
        t for t in transactions
        if t.get("type") == "DEBIT"
    ]

    # 2. Identify salary credits
    salary_credits = [
        t for t in credit_transactions
        if "salary" in t.get("description", "").lower()
    ]

    # 3. Identify other credits
    other_income = [
        t for t in credit_transactions
        if "salary" not in t.get("description", "").lower()
    ]

    salary_income = sum(
        float(t.get("amount", 0))
        for t in salary_credits
    )

    additional_income = sum(
        float(t.get("amount", 0))
        for t in other_income
    )

    total_income = salary_income + additional_income

    # 4. Calculate expenses
    total_expenses = sum(
        float(t.get("amount", 0))
        for t in debit_transactions
    )

    # 5. Categorize essential expenses
    essential_keywords = [
        "rent", "grocery", "electricity",
        "insurance", "mobile", "fuel",
        "medical"
    ]

    essential_expenses = sum(
        float(t.get("amount", 0))
        for t in debit_transactions
        if any(
            keyword in t.get("description", "").lower()
            for keyword in essential_keywords
        )
    )

    discretionary_expenses = (
        total_expenses - essential_expenses
    )

    # 6. Calculate cash flow
    net_cash_flow = total_income - total_expenses

    expense_ratio = (
        (total_expenses / total_income) * 100
        if total_income > 0 else 0
    )

    # 7. Generate cash-flow observations
    observations = []

    if total_income <= 0:
        observations.append(
            "No income credits identified in the statement."
        )

    if net_cash_flow < 0:
        observations.append(
            "Expenses exceed identified income."
        )

    if expense_ratio > 80:
        observations.append(
            "A high proportion of identified income is spent."
        )

    if additional_income > 0:
        observations.append(
            "Additional non-salary credits were identified."
        )

    if not observations:
        observations.append(
            "No major cash-flow warning identified under demo rules."
        )

    # 8. Return complete cash-flow analysis
    return {
        "salary_income": round(salary_income, 2),
        "additional_income": round(additional_income, 2),
        "total_income": round(total_income, 2),
        "total_expenses": round(total_expenses, 2),
        "essential_expenses": round(essential_expenses, 2),
        "discretionary_expenses": round(
            discretionary_expenses, 2
        ),
        "net_cash_flow": round(net_cash_flow, 2),
        "expense_ratio": round(expense_ratio, 2),
        "observations": observations
    }
