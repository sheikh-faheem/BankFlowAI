
import streamlit as st
import pandas as pd


def format_currency(value):
    """Format an amount in Indian Rupees."""
    try:
        return f"₹{float(value):,.0f}"
    except (TypeError, ValueError):
        return "₹0"


def get_decision_status(decision):
    """Support the decision keys used by the decision engine."""

    return str(
        decision.get("loan_decision")
        or decision.get("decision")
        or decision.get("status")
        or "NOT AVAILABLE"
    ).upper()


def get_decision_reasons(decision):
    """Retrieve decision explanations."""
    return (
        decision.get("decision_reasons")
        or decision.get("reasons")
        or []
    )


def render_assessment_results(assessment, loan_request=None):

    decision = assessment.get("final_decision", {})
    loan_request = loan_request or {}

    decision_status = get_decision_status(decision)

    # =====================================================
    # 1. MAIN RESULTS
    # =====================================================

    st.divider()
    st.header("📊 Loan Assessment Results")

    if decision_status == "APPROVED":
        st.success("✅ Loan Recommendation: APPROVED")

    elif decision_status == "REJECTED":
        st.error("❌ Loan Recommendation: REJECTED")

    elif decision_status == "MANUAL_REVIEW":
        st.warning("⚠️ Loan Recommendation: MANUAL REVIEW")

    else:
        st.info(f"Loan Recommendation: {decision_status}")

    # =====================================================
    # 2. LOAN SUMMARY
    # =====================================================

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Requested Amount",
            format_currency(loan_request.get("amount", 0))
        )

    with col2:
        st.metric(
            "Loan Tenure",
            f"{loan_request.get('tenure', 0)} Months"
        )

    agent_keys = [
        "kyc",
        "credit_risk",
        "repayment",
        "fraud",
        "salary",
        "bank_statement",
        "cersai"
    ]

    agent_count = sum(
        isinstance(assessment.get(key), dict)
        for key in agent_keys
    )

    with col3:
        st.metric("Assessment Components", f"{agent_count} / 7")

    # =====================================================
    # 3. AGENT OVERVIEW
    # =====================================================

    st.subheader("🔍 Agent Assessment Overview")

    agents = [
        ("KYC Verification", "kyc", "kyc_status"),
        ("Credit Risk", "credit_risk", "risk_level"),
        ("Repayment History", "repayment", "repayment_status"),
        ("Fraud Assessment", "fraud", "fraud_status"),
        ("Salary Verification", "salary", "status"),
        ("Bank Statement", "bank_statement", "status"),
        ("CERSAI Registry (Simulated)", "cersai", "status")
    ]

    columns = st.columns(3)

    for index, (title, key, status_key) in enumerate(agents):

        result = assessment.get(key, {})

        if not isinstance(result, dict):
            result = {}

        status = result.get(status_key, "NOT AVAILABLE")

        with columns[index % 3]:
            st.markdown(f"**{title}**")
            st.info(str(status).replace("_", " ").title())

    # =====================================================
    # 4. CIBIL BUREAU SNAPSHOT (SIMULATED)
    # =====================================================

    credit_result = assessment.get("credit_risk", {})
    if not isinstance(credit_result, dict):
        credit_result = {}

    st.subheader("🏦 CIBIL Credit Bureau Snapshot")

    cibil_col1, cibil_col2, cibil_col3 = st.columns(3)

    cibil_col1.metric(
        "CIBIL Credit Score",
        credit_result.get("credit_score", "N/A")
    )

    cibil_col2.metric(
        "Credit Bureau",
        credit_result.get("cibil_bureau", "CIBIL")
    )

    cibil_col3.metric(
        "Credit Risk Level",
        credit_result.get("risk_level", "N/A")
    )

    st.write(
        "**Bureau Reference ID:**",
        credit_result.get("cibil_reference_id", "N/A")
    )
    st.write(
        "**Data Source:**",
        credit_result.get("cibil_source", "N/A")
    )

    if credit_result.get("is_simulated"):
        st.info(
            "Simulated CIBIL bureau response. This demonstration uses "
            "mock credit-bureau data and does not connect to live CIBIL "
            "or another credit bureau."
        )
    elif not credit_result:
        st.warning(
            "Credit bureau details are not available in this assessment. "
            "Run a new assessment to retrieve the available mock bureau data."
        )

    # =====================================================
    # 5. DETAILED AGENT ANALYSIS
    # =====================================================

    st.subheader("📋 Detailed Agent Analysis")

    for title, key, status_key in agents:

        result = assessment.get(key, {})

        if not isinstance(result, dict):
            result = {}

        with st.expander(title):

            status = result.get(status_key, "NOT AVAILABLE")

            st.write(f"**Status:** {status}")

            # -------------------------------------------------
            # KYC VERIFICATION
            # -------------------------------------------------

            if key == "kyc":

                col1, col2, col3 = st.columns(3)

                col1.metric(
                    "Total Documents",
                    result.get("total_documents", 0)
                )

                col2.metric(
                    "Verified Documents",
                    result.get("verified_documents", 0)
                )

                col3.metric(
                    "Rejected Documents",
                    result.get("rejected_documents", 0)
                )

                st.json(result)

            # -------------------------------------------------
            # CREDIT RISK
            # -------------------------------------------------

            elif key == "credit_risk":

                col1, col2, col3 = st.columns(3)

                col1.metric(
                    "Credit Score",
                    result.get("credit_score", "N/A")
                )

                col2.metric(
                    "Outstanding Debt",
                    format_currency(
                        result.get("outstanding_debt", 0)
                    )
                )

                col3.metric(
                    "Risk Level",
                    result.get("risk_level", "N/A")
                )

                st.write(
                    "**Annual Income:**",
                    format_currency(result.get("annual_income", 0))
                )

                st.write(
                    "**Debt-to-Income Proxy:**",
                    f"{result.get('debt_to_income_ratio', 0) * 100:.1f}%"
                )

                st.write(
                    "**Credit Utilization:**",
                    f"{result.get('credit_utilization', 0)}%"
                )

                reasons = result.get("risk_reasons", [])

                if reasons:
                    st.write("**Risk Factors**")

                    for reason in reasons:
                        st.warning(reason)

                st.write("**Credit Bureau:**", result.get("cibil_bureau", "N/A"))
                st.write("**Bureau Reference ID:**", result.get("cibil_reference_id", "N/A"))
                st.write("**Data Source:**", result.get("cibil_source", "N/A"))

                if result.get("is_simulated"):
                    st.info(
                        "Simulated credit bureau response. This demo does not "
                        "connect to a live CIBIL or other credit bureau service."
                    )

                st.caption(
                    "Credit risk is evaluated using configurable "
                    "demonstration thresholds."
                )

            # -------------------------------------------------
            # REPAYMENT HISTORY
            # -------------------------------------------------

            elif key == "repayment":

                col1, col2, col3 = st.columns(3)

                col1.metric(
                    "Total Payments",
                    result.get("total_repayments", 0)
                )

                col2.metric(
                    "Paid",
                    f"{result.get('paid_percentage', 0)}%"
                )

                col3.metric(
                    "Missed",
                    f"{result.get('missed_percentage', 0)}%"
                )

                st.write(
                    "**Late Payments:**",
                    f"{result.get('late_percentage', 0)}%"
                )

                st.write(
                    "**Average Late Days:**",
                    result.get("average_late_days", 0)
                )

                for reason in result.get("risk_reasons", []):
                    st.warning(reason)

                st.caption(
                    "Repayment records in this demonstration are simulated "
                    "and do not represent verified historical bank records."
                )

            # -------------------------------------------------
            # FRAUD ASSESSMENT
            # -------------------------------------------------

            elif key == "fraud":

                col1, col2 = st.columns(2)

                col1.metric(
                    "Total Alerts",
                    result.get("total_alerts", 0)
                )

                col2.metric(
                    "Fraud Status",
                    str(result.get("fraud_status", "N/A")).replace(
                        "_", " "
                    ).title()
                )

                st.json(result)

            # -------------------------------------------------
            # SALARY VERIFICATION
            # -------------------------------------------------

            elif key == "salary":

                salary_details = result.get("salary_details", {})
                validation = result.get("validation", {})

                if salary_details:

                    col1, col2, col3 = st.columns(3)

                    col1.metric(
                        "Gross Salary",
                        format_currency(
                            salary_details.get("gross_salary", 0)
                        )
                    )

                    col2.metric(
                        "Total Deductions",
                        format_currency(
                            salary_details.get("total_deductions", 0)
                        )
                    )

                    col3.metric(
                        "Net Salary",
                        format_currency(
                            salary_details.get("net_salary", 0)
                        )
                    )

                    st.write(
                        "**Employer:**",
                        salary_details.get("employer_name", "N/A")
                    )

                    st.write(
                        "**Salary Period:**",
                        salary_details.get("salary_month", "N/A")
                    )

                if validation:
                    st.write("**Validation Results**")
                    st.json(validation)

                st.caption(
                    "The demo checks extracted identity details and salary "
                    "arithmetic; it does not independently authenticate "
                    "the employer or salary slip."
                )

            # -------------------------------------------------
            # BANK STATEMENT ANALYSIS
            # -------------------------------------------------

            elif key == "bank_statement":

                cash_flow = result.get("cash_flow", {})

                if cash_flow:

                    col1, col2, col3 = st.columns(3)

                    col1.metric(
                        "Total Income",
                        format_currency(
                            cash_flow.get("total_income", 0)
                        )
                    )

                    col2.metric(
                        "Total Expenses",
                        format_currency(
                            cash_flow.get("total_expenses", 0)
                        )
                    )

                    col3.metric(
                        "Net Cash Flow",
                        format_currency(
                            cash_flow.get("net_cash_flow", 0)
                        )
                    )

                    st.write("**Monthly Cash Flow Breakdown**")

                    chart_data = pd.DataFrame({
                        "Category": [
                            "Salary Income",
                            "Additional Income",
                            "Essential Expenses",
                            "Discretionary Expenses"
                        ],
                        "Amount": [
                            cash_flow.get("salary_income", 0),
                            cash_flow.get("additional_income", 0),
                            cash_flow.get("essential_expenses", 0),
                            cash_flow.get("discretionary_expenses", 0)
                        ]
                    })

                    st.bar_chart(
                        chart_data.set_index("Category")
                    )

                    st.metric(
                        "Expense Ratio",
                        f"{cash_flow.get('expense_ratio', 0)}%"
                    )

                statement_details = result.get(
                    "statement_details", {}
                )

                transactions = statement_details.get(
                    "transactions", []
                )

                if transactions:
                    st.write("**Bank Transactions**")

                    st.dataframe(
                        pd.DataFrame(transactions),
                        use_container_width=True,
                        hide_index=True
                    )

                for observation in result.get("observations", []):
                    st.info(observation)

                st.caption(
                    "Cash-flow categories are estimates based on one "
                    "synthetic monthly bank statement."
                )

            # -------------------------------------------------
            # SIMULATED CERSAI REGISTRY CHECK
            # -------------------------------------------------

            elif key == "cersai":

                col1, col2, col3 = st.columns(3)

                registry_result = result.get("registry_result", {})

                col1.metric(
                    "Registry Status",
                    str(result.get("status", "N/A")).replace("_", " ").title()
                )

                col2.metric(
                    "Records Found",
                    registry_result.get("records_found", "N/A")
                )

                col3.metric(
                    "Risk Level",
                    result.get("risk_level", "N/A")
                )

                st.write("**Source:**", result.get("source", "N/A"))
                st.write("**Reference ID:**", result.get("reference_id", "N/A"))

                search_details = result.get("search_details", {})
                if search_details:
                    st.write("**Applicant Name:**", search_details.get("applicant_name") or "Not supplied")
                    st.write("**Search Type:**", search_details.get("asset_type", "N/A"))
                    st.write("**Search Timestamp:**", search_details.get("search_timestamp", "N/A"))

                st.write(
                    "**Existing Charges:**",
                    "Yes" if registry_result.get("existing_charges") else "No"
                )

                for reason in result.get("risk_reasons", []):
                    st.warning(reason)

                st.info(
                    "This is a simulated CERSAI-style registry response for "
                    "the assignment demo. It is not a live CERSAI search or "
                    "an authoritative collateral clearance. For this personal "
                    "loan demo, treat the result as informational only."
                )

                st.caption(result.get("message", "No additional registry details."))

    # =====================================================
    # 5. DECISION EXPLANATION
    # =====================================================

    st.subheader("📝 Decision Explanation")

    reasons = get_decision_reasons(decision)

    if reasons:

        for reason in reasons:
            st.warning(reason)

    elif decision_status == "APPROVED":

        st.success(
            "No review reasons were returned by the decision engine."
        )

    else:

        st.info(
            "No decision explanation was returned."
        )

    with st.expander("View Complete Decision Output"):
        st.json(decision)

    st.caption(
        "This is a synthetic demonstration. The platform provides "
        "AI-assisted recommendations; final lending decisions must "
        "be made by an authorised credit officer."
    )
