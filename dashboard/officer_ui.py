import streamlit as st
import pandas as pd
import html
from datetime import datetime, timezone

from utils.bigquery_client import (
    save_officer_decision,
    get_officer_decision_history
)


# =========================================================
# 1. OFFICER DASHBOARD STYLING
# (metrics, expanders, forms and tables are styled globally
#  in app.py; only officer-specific components live here)
# =========================================================

def apply_officer_styles():

    st.markdown(
        """
        <style>

        .officer-muted {
            color: #4a5b78 !important;
            font-size: 14px;
            line-height: 1.6;
        }

        .agent-card {
            background: rgba(255, 255, 255, 0.62);
            -webkit-backdrop-filter: blur(16px) saturate(140%);
            backdrop-filter: blur(16px) saturate(140%);
            border: 1px solid rgba(255, 255, 255, 0.9);
            border-radius: 18px;
            padding: 20px 22px;
            min-height: 112px;
            margin-bottom: 14px;
            box-shadow: 0 10px 28px rgba(31, 55, 120, 0.10);
        }

        .agent-title {
            font-size: 14px;
            font-weight: 700;
            color: #2b3d5c !important;
            margin-bottom: 16px;
        }

        .status-pill {
            display: inline-block;
            padding: 7px 14px;
            border-radius: 999px;
            font-size: 12.5px;
            font-weight: 700;
        }

        .status-success {
            background: #dcfce7;
            color: #166534 !important;
        }

        .status-warning {
            background: #fef3c7;
            color: #92400e !important;
        }

        .status-danger {
            background: #fee2e2;
            color: #991b1b !important;
        }

        .status-neutral {
            background: #dbeafe;
            color: #1e40af !important;
        }

        .reason-card {
            background: rgba(255, 255, 255, 0.66);
            -webkit-backdrop-filter: blur(14px);
            backdrop-filter: blur(14px);
            border: 1px solid rgba(255, 255, 255, 0.9);
            border-left: 5px solid #f59e0b;
            border-radius: 16px;
            padding: 16px 20px;
            margin-bottom: 12px;
            color: #1e293b !important;
            font-size: 14.5px;
            line-height: 1.65;
            box-shadow: 0 8px 22px rgba(31, 55, 120, 0.08);
        }

        .reason-number {
            color: #2f5bea;
            font-size: 12.5px;
            font-weight: 800;
            margin-bottom: 5px;
        }

        .section-description {
            color: #4a5b78 !important;
            font-size: 13.5px;
            margin-bottom: 15px;
        }

        .officer-reco {
            border-radius: 18px;
            padding: 20px 24px;
            margin: 6px 0 12px;
            border: 1px solid rgba(255, 255, 255, 0.9);
            -webkit-backdrop-filter: blur(14px);
            backdrop-filter: blur(14px);
            box-shadow: 0 10px 28px rgba(31, 55, 120, 0.12);
        }

        .officer-reco-label {
            font-size: 13px;
            font-weight: 700;
            color: #475569 !important;
            margin-bottom: 4px;
        }

        .officer-reco-value {
            font-size: 22px;
            font-weight: 800;
            letter-spacing: -0.01em;
        }

        </style>
        """,
        unsafe_allow_html=True
    )


# =========================================================
# 2. HELPER FUNCTIONS
# =========================================================

def format_currency(value):

    try:
        return f"₹{float(value):,.0f}"

    except (TypeError, ValueError):
        return "₹0"


def get_ai_recommendation(decision):

    if not isinstance(decision, dict):
        return "NOT AVAILABLE"

    return str(
        decision.get("loan_decision")
        or decision.get("decision")
        or decision.get("status")
        or "NOT AVAILABLE"
    ).upper()


def render_recommendation(recommendation):

    # (background, text colour, accent bar)
    tones = {
        "APPROVED": ("rgba(220,252,231,.80)", "#166534", "#22c55e"),
        "REJECTED": ("rgba(254,226,226,.82)", "#991b1b", "#ef4444"),
        "MANUAL_REVIEW": ("rgba(254,243,199,.84)", "#92400e", "#f59e0b"),
    }

    bg, fg, accent = tones.get(
        recommendation,
        ("rgba(219,234,254,.82)", "#1e40af", "#3b82f6")
    )

    safe_value = html.escape(str(recommendation))

    st.markdown(
        f"""
        <div class="officer-reco"
             style="background:{bg};border-left:6px solid {accent};">
            <div class="officer-reco-label">AI Recommendation</div>
            <div class="officer-reco-value" style="color:{fg};">
                {safe_value}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


def get_status_style(status):

    status_text = str(status).upper()

    if any(value in status_text for value in [
        "VERIFIED",
        "NO ALERTS",
        "LOW"
    ]):

        return "status-success"

    if any(value in status_text for value in [
        "REJECTED",
        "HIGH",
        "FAILED"
    ]):

        return "status-danger"

    if any(value in status_text for value in [
        "REVIEW",
        "MEDIUM",
        "AVERAGE",
        "PENDING"
    ]):

        return "status-warning"

    return "status-neutral"


# =========================================================
# 3. AGENT STATUS CARD
# =========================================================

def render_agent_card(title, status):

    safe_title = html.escape(str(title))

    status_text = html.escape(
        str(status).replace("_", " ").title()
    )

    css_class = get_status_style(status)

    card_html = (
        f'<div class="agent-card">'
        f'<div class="agent-title">{safe_title}</div>'
        f'<span class="status-pill {css_class}">'
        f'{status_text}'
        f'</span>'
        f'</div>'
    )

    st.markdown(
        card_html,
        unsafe_allow_html=True
    )


# =========================================================
# 4. AI DECISION REASON CARD
# =========================================================

def render_reason_card(index, reason):

    safe_reason = html.escape(str(reason))

    reason_html = (
        '<div class="reason-card">'
        f'<div class="reason-number">Finding {index}</div>'
        f'<div>{safe_reason}</div>'
        '</div>'
    )

    st.markdown(
        reason_html,
        unsafe_allow_html=True
    )


# =========================================================
# 5. MAIN CREDIT OFFICER DASHBOARD
# =========================================================

def render_officer_dashboard(
    assessment,
    loan_request=None,
    applicant_name="Applicant"
):

    apply_officer_styles()

    loan_request = loan_request or {}

    if not isinstance(assessment, dict):

        st.error("Invalid assessment data.")

        return

    decision = assessment.get(
        "final_decision",
        {}
    )

    if not isinstance(decision, dict):
        decision = {}

    ai_recommendation = get_ai_recommendation(
        decision
    )

    reasons = (
        decision.get("decision_reasons")
        or decision.get("reasons")
        or []
    )

    if isinstance(reasons, str):
        reasons = [reasons]

    customer_id = assessment.get(
        "customer_id",
        "N/A"
    )

    # =====================================================
    # HEADER
    # =====================================================

    st.title("Credit Officer Workspace")

    st.markdown(
        """
        <p class="officer-muted">
            Review applicant information, inspect AI assessment
            evidence and record an independent credit decision.
        </p>
        """,
        unsafe_allow_html=True
    )

    st.divider()

    # =====================================================
    # APPLICANT OVERVIEW
    # =====================================================

    st.subheader("Applicant Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Applicant",
        applicant_name
    )

    col2.metric(
        "Requested Amount",
        format_currency(
            loan_request.get("amount", 0)
        )
    )

    col3.metric(
        "Loan Tenure",
        f"{loan_request.get('tenure', 0)} Months"
    )

    st.caption(
        f"Customer ID: {customer_id}"
    )

    st.divider()

    # =====================================================
    # AI RECOMMENDATION
    # =====================================================

    st.subheader("AI Assessment Recommendation")

    render_recommendation(ai_recommendation)

    st.caption(
        "The AI recommendation is advisory. "
        "The authorised credit officer is responsible "
        "for the final loan decision."
    )

    st.divider()

    # =====================================================
    # AGENT RESULTS
    # =====================================================

    st.subheader("Assessment Agent Results")

    st.caption(
        "Overview of the seven assessment components. CIBIL is displayed within Credit Risk; CERSAI is a separate simulated registry check."
    )

    agent_details = [
        ("KYC Verification", "kyc", "kyc_status"),
        ("Credit Risk", "credit_risk", "risk_level"),
        ("Repayment History", "repayment", "repayment_status"),
        ("Fraud Assessment", "fraud", "fraud_status"),
        ("Salary Verification", "salary", "status"),
        ("Bank Statement", "bank_statement", "status"),
        ("CERSAI Registry (Simulated)", "cersai", "status")
    ]

    agent_columns = st.columns(3)

    for index, (title, key, status_key) in enumerate(
        agent_details
    ):

        result = assessment.get(key, {})

        if not isinstance(result, dict):
            result = {}

        status = result.get(
            status_key,
            "NOT AVAILABLE"
        )

        with agent_columns[index % 3]:

            render_agent_card(
                title,
                status
            )

    st.divider()

    # =====================================================
    # CIBIL CREDIT BUREAU SNAPSHOT
    # =====================================================

    st.subheader("CIBIL Credit Bureau Snapshot")
    st.caption(
        "Credit bureau information used by the Credit Risk assessment."
    )

    credit_result = assessment.get("credit_risk", {})
    if not isinstance(credit_result, dict):
        credit_result = {}

    cibil_score = credit_result.get("credit_score")
    cibil_bureau = (
        credit_result.get("cibil_bureau")
        or credit_result.get("credit_bureau")
        or credit_result.get("bureau")
        or "NOT AVAILABLE"
)
    cibil_reference = credit_result.get("cibil_reference_id") or credit_result.get("reference_id") or "NOT AVAILABLE"
    cibil_source = credit_result.get("cibil_source") or credit_result.get("source") or "NOT AVAILABLE"
    credit_risk_level = credit_result.get("risk_level", "NOT AVAILABLE")

    cibil_col1, cibil_col2, cibil_col3 = st.columns(3)

    cibil_col1.metric(
        "CIBIL Credit Score",
        str(cibil_score) if cibil_score is not None else "NOT AVAILABLE"
    )
    cibil_col2.metric(
        "Credit Bureau",
        str(cibil_bureau).upper()
    )
    cibil_col3.metric(
        "Credit Risk Level",
        str(credit_risk_level).replace("_", " ").upper()
    )

    st.write(f"**Bureau Reference ID:** {cibil_reference}")
    st.write(f"**Data Source:** {cibil_source}")

    if credit_result.get("is_simulated", False):
        st.warning(
            "Simulated CIBIL data: this demo uses a mock bureau response. "
            "It is not connected to the live CIBIL bureau and must not be "
            "treated as an actual credit report."
        )
    elif cibil_score is None:
        st.info(
            "CIBIL score details are not present in this assessment. "
            "Run a fresh assessment if this record predates the mock CIBIL integration."
        )

    st.divider()

    # =====================================================
    # AI DECISION EXPLANATION
    # =====================================================

    st.subheader("AI Decision Explanation")

    st.markdown(
        """
        <p class="officer-muted">
            Key findings that influenced the AI-generated
            loan recommendation. Review these factors before
            making your final decision.
        </p>
        """,
        unsafe_allow_html=True
    )

    if reasons:

        for index, reason in enumerate(
            reasons,
            start=1
        ):

            render_reason_card(
                index,
                reason
            )

    else:

        st.success(
            "No adverse findings were reported by the assessment."
        )

    st.divider()

    # =====================================================
    # DETAILED ASSESSMENT EVIDENCE
    # =====================================================

    st.subheader("Detailed Assessment Evidence")

    st.markdown(
        """
        <p class="section-description">
            Expand each section to inspect the individual
            agent output and supporting assessment information.
        </p>
        """,
        unsafe_allow_html=True
    )

    evidence_descriptions = {
        "kyc": (
            "Identity verification and KYC document findings."
        ),

        "credit_risk": (
            "Credit score, CIBIL bureau details, outstanding debt and risk indicators."
        ),

        "repayment": (
            "Repayment performance and payment history."
        ),

        "fraud": (
            "Fraud alerts and suspicious activity findings."
        ),

        "salary": (
            "Salary document verification results."
        ),

        "bank_statement": (
            "Income, expenses and cash-flow analysis."
        ),
        "cersai": (
            "Simulated CERSAI registry response and reported security-interest records."
        )
    }

    for title, key, _ in agent_details:

        result = assessment.get(
            key,
            {}
        )

        if not isinstance(result, dict):
            result = {}

        with st.expander(
            f"{title} — View Evidence",
            expanded=False
        ):

            st.caption(
                evidence_descriptions.get(key, "")
            )

            if result:

                if key == "cersai":
                    st.warning(
                        "Simulated CERSAI result only. This demo does not connect "
                        "to the live CERSAI registry. For this personal-loan "
                        "workflow, the result is informational and is not an "
                        "authoritative collateral or security-clearance check."
                    )

                st.json(result)

            else:

                st.info(
                    "No detailed information is available "
                    "for this assessment agent."
                )

    st.divider()

    # =====================================================
    # OFFICER FINAL DECISION
    # =====================================================

    st.subheader("Credit Officer Final Decision")

    st.markdown(
        """
        <p class="officer-muted">
            Record your independent decision after reviewing
            the applicant information and AI assessment evidence.
        </p>
        """,
        unsafe_allow_html=True
    )

    st.info(
        "Human oversight: the AI recommendation is advisory. "
        "The authorised credit officer retains responsibility "
        "for the final loan decision."
    )

    with st.form("officer_decision_form"):

        officer_name = st.text_input(
            "Credit Officer Name",
            key="officer_name"
        )

        officer_decision = st.selectbox(
            "Select Final Decision",
            [
                "Select a decision",
                "APPROVED",
                "REJECTED",
                "FURTHER REVIEW REQUIRED"
            ],
            key="officer_decision"
        )

        officer_comments = st.text_area(
            "Officer Comments / Decision Notes",
            placeholder=(
                "Enter the reason supporting your decision..."
            ),
            height=120,
            key="officer_comments"
        )

        submitted = st.form_submit_button(
            "Submit Officer Decision",
            type="primary",
            use_container_width=True
        )

    if submitted:

        if not officer_name.strip():

            st.error(
                "Please enter the officer's name."
            )

        elif officer_decision == "Select a decision":

            st.error(
                "Please select a final decision."
            )

        elif not officer_comments.strip():

            st.error(
                "Please enter decision notes."
            )

        else:

            officer_record = {
                "customer_id": customer_id,

                "applicant_name": applicant_name,

                "requested_amount": loan_request.get(
                    "amount", 0
                ),

                "loan_tenure": loan_request.get(
                    "tenure", 0
                ),

                "ai_recommendation": ai_recommendation,

                "officer_name": officer_name.strip(),

                "officer_decision": officer_decision,

                "officer_comments": officer_comments.strip(),

                "decision_timestamp": datetime.now(
                    timezone.utc
                ).isoformat()
            }

            try:

                save_officer_decision(
                    officer_record
                )

                st.success(
                    "Officer decision successfully saved to BigQuery!"
                )

                st.rerun()

            except Exception as error:

                st.error(
                    f"Unable to save officer decision: {error}"
                )

    st.divider()

    # =====================================================
    # DECISION HISTORY
    # =====================================================

    st.subheader("Decision History")

    st.markdown(
        """
        <p class="officer-muted">
            Review previously recorded credit officer decisions
            retrieved from Google BigQuery.
        </p>
        """,
        unsafe_allow_html=True
    )

    try:

        history = get_officer_decision_history(
            customer_id
        )

        if history:

            latest_record = history[0]

            st.markdown(
                "#### Latest Recorded Officer Decision"
            )

            history_col1, history_col2 = st.columns(2)

            history_col1.metric(
                "Officer's Final Decision",
                latest_record["officer_decision"]
            )

            history_col2.metric(
                "AI Recommendation",
                latest_record["ai_recommendation"]
            )

            st.write(
                f"**Officer:** {latest_record['officer_name']}"
            )

            st.write(
                f"**Comments:** {latest_record['officer_comments']}"
            )

            st.write(
                f"**Recorded At:** "
                f"{latest_record['decision_timestamp']}"
            )

            with st.expander(
                "View Complete Latest Decision Record"
            ):

                st.json(latest_record)

            st.divider()

            st.markdown(
                "#### Previous Decisions"
            )

            history_data = []

            for record in history:

                history_data.append({

                    "Applicant": record["applicant_name"],

                    "Requested Amount": format_currency(
                        record["requested_amount"]
                    ),

                    "Loan Tenure": (
                        f"{record['loan_tenure']} Months"
                    ),

                    "AI Recommendation": (
                        record["ai_recommendation"]
                    ),

                    "Officer Decision": (
                        record["officer_decision"]
                    ),

                    "Officer": record["officer_name"],

                    "Recorded At": str(
                        record["decision_timestamp"]
                    )

                })

            history_df = pd.DataFrame(
                history_data
            )

            st.dataframe(
                history_df,
                use_container_width=True,
                hide_index=True
            )

            st.caption(
                f"Total decisions retrieved from BigQuery: "
                f"{len(history)}"
            )

            st.markdown(
                "#### Individual Decision Records"
            )

            for index, record in enumerate(
                history,
                start=1
            ):

                with st.expander(
                    f"Decision {index} — "
                    f"{record['applicant_name']} "
                    f"({record['officer_decision']})"
                ):

                    st.json(record)

        else:

            st.info(
                "No officer decisions have been recorded "
                "for this applicant yet."
            )

    except Exception as error:

        st.error(
            f"Unable to retrieve decision history: {error}"
        )

    # =====================================================
    # FOOTER
    # =====================================================

    st.divider()

    st.caption(
        "BankFlow AI | AI-assisted assessment with "
        "human-controlled loan decisions | Google BigQuery"
    )