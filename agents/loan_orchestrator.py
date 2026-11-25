

from agents.kyc_agent import verify_kyc
from agents.credit_risk_agent import assess_credit_risk
from agents.repayment_agent import assess_repayment_history
from agents.fraud_agent import assess_fraud_risk
from agents.salary_agent import verify_salary
from agents.loan_decision_engine import make_loan_decision
from agents.bank_statement_agent import analyze_bank_statement

from services.mock_cersai_service import search_cersai_records


def assess_loan(customer_id):

    print("Starting loan assessment...")

    # 1. KYC verification
    kyc_result = verify_kyc(customer_id)

    # 2. Credit risk assessment using mock CIBIL data
    credit_result = assess_credit_risk(customer_id)

    # 3. Repayment history assessment
    repayment_result = assess_repayment_history(customer_id)

    # 4. Fraud risk assessment
    fraud_result = assess_fraud_risk(customer_id)

    # 5. Salary verification
    salary_result = verify_salary(customer_id)

    # 6. Bank statement analysis
    bank_statement_result = analyze_bank_statement(customer_id)

    # 7. Simulated CERSAI registry lookup
    cersai_result = search_cersai_records(
        customer_id=customer_id,
        applicant_name=None,
        asset_type="PERSONAL_LOAN"
    )

    # 8. Combine all agent results
    assessment = {
        "customer_id": customer_id,
        "kyc": kyc_result,
        "credit_risk": credit_result,
        "repayment": repayment_result,
        "fraud": fraud_result,
        "salary": salary_result,
        "bank_statement": bank_statement_result,
        "cersai": cersai_result
    }

    # 9. Generate final loan decision
    decision = make_loan_decision(assessment)

    assessment["final_decision"] = decision

    return assessment
