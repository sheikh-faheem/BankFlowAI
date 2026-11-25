
import sys
from pathlib import Path

# =========================================================
# 1. PROJECT PATH CONFIGURATION
# =========================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


# =========================================================
# 2. IMPORTS
# =========================================================

import streamlit as st

from utils.bigquery_client import (
    get_customer_details,
    get_all_customers,
    save_assessment_result,
    get_latest_assessment
)

from dashboard.results_ui import render_assessment_results
from officer_ui import render_officer_dashboard


# =========================================================
# 3. APPLICATION CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="BankFlow AI | Personal Loan Platform",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================================================
# 4. GLOBAL UI STYLING
# =========================================================

def apply_global_styles():

    st.markdown(
        """
        <style>

        .stApp {
            background-color: #f5f8fc !important;
            color: #1e293b !important;
        }

        .block-container {
            padding-top: 2rem;
            padding-bottom: 3rem;
            max-width: 1450px;
        }

        h1, h2, h3, h4, h5 {
            color: #17365d !important;
            font-weight: 700 !important;
        }

        p, span, label, li, div {
            color: inherit;
        }

        .stMarkdown,
        .stMarkdown p,
        .stCaption,
        [data-testid="stCaptionContainer"] {
            color: #475569 !important;
        }

        section[data-testid="stSidebar"] {
            background-color: #ffffff !important;
            border-right: 1px solid #e2e8f0;
        }

        section[data-testid="stSidebar"] * {
            color: #334155 !important;
        }

        section[data-testid="stSidebar"] h1,
        section[data-testid="stSidebar"] h2 {
            color: #173b70 !important;
        }

        section[data-testid="stSidebar"] label {
            color: #334155 !important;
        }

        .stTextInput label,
        .stNumberInput label,
        .stSelectbox label,
        .stTextArea label,
        .stRadio label,
        .stCheckbox label {
            color: #334155 !important;
            font-weight: 600 !important;
        }

        .stTextInput input,
        .stNumberInput input,
        .stTextArea textarea {
            background-color: #ffffff !important;
            color: #1e293b !important;
            border: 1px solid #cbd5e1 !important;
            border-radius: 8px !important;
        }

        .stTextInput input:disabled,
        .stNumberInput input:disabled {
            background-color: #edf2f7 !important;
            color: #334155 !important;
            -webkit-text-fill-color: #334155 !important;
            opacity: 1 !important;
        }

        div[data-baseweb="select"] > div {
            background-color: #ffffff !important;
            border-color: #cbd5e1 !important;
        }

        div[data-baseweb="select"] * {
            color: #1e293b !important;
        }

        div[data-testid="stMetric"] {
            background-color: #ffffff !important;
            border: 1px solid #e2e8f0 !important;
            border-radius: 12px !important;
            padding: 18px !important;
        }

        div[data-testid="stMetricLabel"] {
            color: #64748b !important;
        }

        div[data-testid="stMetricValue"] {
            color: #173b70 !important;
        }

        div.stButton > button,
        div.stFormSubmitButton > button {
            border-radius: 8px !important;
            font-weight: 600 !important;
            min-height: 42px;
        }

        div[data-testid="stAlert"] {
            border-radius: 9px !important;
        }

        div[data-testid="stDataFrame"] {
            border: 1px solid #e2e8f0;
            border-radius: 10px;
            overflow: hidden;
        }

        hr {
            border-color: #e2e8f0 !important;
        }

        </style>
        """,
        unsafe_allow_html=True
    )


apply_global_styles()


# =========================================================
# 5. HELPER FUNCTIONS
# =========================================================

def get_decision_status(decision):

    if not isinstance(decision, dict):
        return "NOT AVAILABLE"

    return str(
        decision.get("loan_decision")
        or decision.get("decision")
        or decision.get("status")
        or "NOT AVAILABLE"
    ).upper()


def get_applicant_name(customer):

    if not customer:
        return "Applicant"

    return (
        f"{customer.get('first_name', '')} "
        f"{customer.get('last_name', '')}"
    ).strip()


def get_applicant_label(customer):

    name = get_applicant_name(customer)

    city = str(customer.get("city") or "Unknown city")

    customer_id = str(customer.get("customer_id", ""))

    short_id = customer_id[:8]

    return f"{name} | {city} | ID: {short_id}"


def clear_assessment_session():

    keys_to_clear = [
        "assessment",
        "loan_request",
        "assessment_id",
        "assessment_customer_id"
    ]

    for key in keys_to_clear:
        st.session_state.pop(key, None)


def synchronize_selected_applicant(customer_id):

    """
    Prevent assessment data from one applicant
    from being displayed for another applicant.
    """

    previous_customer_id = st.session_state.get(
        "assessment_customer_id"
    )

    if previous_customer_id != customer_id:

        clear_assessment_session()


def restore_latest_assessment(customer_id):

    """
    Restore only the latest assessment belonging
    to the currently selected applicant.
    """

    clear_assessment_session()

    saved_record = get_latest_assessment(customer_id)

    if not saved_record:
        return False

    st.session_state["assessment"] = (
        saved_record["assessment_payload"]
    )

    st.session_state["loan_request"] = {
        "amount": float(saved_record["requested_amount"]),
        "tenure": int(saved_record["loan_tenure"])
    }

    st.session_state["assessment_id"] = (
        saved_record["assessment_id"]
    )

    st.session_state["assessment_customer_id"] = customer_id

    return True


def load_applicant_details(customer_id):

    return get_customer_details(customer_id)


# =========================================================
# 6. APPLICATION HEADER
# =========================================================

header_col1, header_col2 = st.columns([3, 1])

with header_col1:

    st.title("🏦 BankFlow AI")

    st.markdown(
        """
        **AI-Powered Personal Loan Assessment Platform**

        Intelligent assessment. Explainable recommendations.
        Human-controlled approvals.
        """
    )

with header_col2:

    st.markdown(
        """
        <div style="
            background:#eaf2ff;
            border:1px solid #d6e5fb;
            border-radius:10px;
            padding:14px;
            text-align:center;
            margin-top:12px;
        ">
            <span style="
                color:#1d4ed8;
                font-weight:600;
                font-size:13px;
            ">
                DEMONSTRATION ENVIRONMENT
            </span>
        </div>
        """,
        unsafe_allow_html=True
    )

st.divider()


# =========================================================
# 7. SIDEBAR AND APPLICANT SELECTION
# =========================================================

st.sidebar.title("🏦 BankFlow AI")
st.sidebar.caption("PERSONAL LOAN PLATFORM")
st.sidebar.divider()


# =========================================================
# 8. FETCH APPLICANTS FROM BIGQUERY
# =========================================================

try:
    customers = get_all_customers()

    if not customers:
        st.error("No applicants found in BigQuery.")
        st.stop()

    # Build a lookup so the selected applicant's full record is
    # available without making a separate query for every option.
    customer_lookup = {
        str(customer["customer_id"]): customer
        for customer in customers
        if customer.get("customer_id")
    }

    customer_ids = list(customer_lookup.keys())

    if not customer_ids:
        st.error("BigQuery returned applicants without customer IDs.")
        st.stop()

    # Use the first applicant alphabetically only as the initial
    # selection. The user can change it from the sidebar dropdown.
    if (
        "selected_customer_id" not in st.session_state
        or st.session_state["selected_customer_id"] not in customer_lookup
    ):
        st.session_state["selected_customer_id"] = customer_ids[0]

    st.sidebar.subheader("👤 Select Applicant")

    selected_customer_id = st.sidebar.selectbox(
        "Choose an applicant",
        options=customer_ids,
        format_func=lambda customer_id: get_applicant_label(
            customer_lookup[customer_id]
        ),
        key="selected_customer_id"
    )

    selected_customer = customer_lookup[selected_customer_id]
    selected_applicant_name = get_applicant_name(selected_customer)

    st.sidebar.success(f"Selected: {selected_applicant_name}")
    st.sidebar.caption(f"Customer ID: {selected_customer_id}")

    # Clear any previously displayed assessment if the applicant changed.
    synchronize_selected_applicant(selected_customer_id)

except Exception as error:
    st.error(f"Unable to retrieve applicants from BigQuery: {error}")
    st.stop()


st.sidebar.divider()

page = st.sidebar.radio(
    "WORKSPACE",
    [
        "Applicant Assessment",
        "Credit Officer Dashboard",
        "About the Platform"
    ]
)

st.sidebar.divider()

st.sidebar.markdown(
    """
    **Platform Overview**

    - Applicant verification
    - AI risk assessment
    - Financial analysis
    - Officer decision management
    """
)

st.sidebar.divider()

st.sidebar.caption(
    "Powered by Python, Streamlit and Google BigQuery"
)


# 9. APPLICANT ASSESSMENT
# =========================================================

if page == "Applicant Assessment":

    st.header("Applicant Assessment")

    st.caption(
        "Review applicant information and initiate an AI-assisted "
        "personal loan assessment."
    )

    try:

        # -------------------------------------------------
        # Fetch selected applicant information
        # -------------------------------------------------

        customer = load_applicant_details(
            selected_customer_id
        )

        if not customer:

            st.error("Selected applicant not found in BigQuery.")
            st.stop()

        applicant_name = get_applicant_name(customer)

        # -------------------------------------------------
        # Restore previous assessment if available
        # -------------------------------------------------

        if "assessment" not in st.session_state:

            try:

                restored = restore_latest_assessment(
                    selected_customer_id
                )

                if restored:

                    st.info(
                        "Previous assessment restored from BigQuery."
                    )

                else:

                    st.info(
                        "No previous assessment found for this applicant. "
                        "You can initiate a new assessment."
                    )

            except Exception as error:

                st.warning(
                    f"Could not restore previous assessment: {error}"
                )

        # -------------------------------------------------
        # Applicant information
        # -------------------------------------------------

        st.subheader("👤 Applicant Information")

        info_col1, info_col2 = st.columns(2)

        with info_col1:

            st.text_input(
                "Applicant Name",
                value=applicant_name,
                disabled=True
            )

            st.text_input(
                "Customer ID",
                value=selected_customer_id,
                disabled=True
            )

            st.text_input(
                "Email",
                value=str(customer.get("email") or "N/A"),
                disabled=True
            )

        with info_col2:

            st.text_input(
                "Date of Birth",
                value=str(customer.get("date_of_birth", "N/A")),
                disabled=True
            )

            st.text_input(
                "KYC Status in Database",
                value=str(customer.get("kyc_status", "N/A")),
                disabled=True
            )

            st.text_input(
                "Occupation",
                value=str(customer.get("occupation") or "N/A"),
                disabled=True
            )

        st.divider()

        # -------------------------------------------------
        # Loan request
        # -------------------------------------------------

        st.subheader("💰 Loan Request")

        loan_col1, loan_col2 = st.columns(2)

        with loan_col1:

            loan_amount = st.number_input(
                "Requested Loan Amount (₹)",
                min_value=10000,
                max_value=1000000,
                value=200000,
                step=10000,
                key="requested_loan_amount"
            )

        with loan_col2:

            tenure = st.selectbox(
                "Loan Tenure (Months)",
                [12, 24, 36, 48, 60],
                key="requested_loan_tenure"
            )

        st.caption(
            "The requested amount and tenure are captured for this demo. "
            "The current assessment agents do not yet use these values "
            "in their risk calculations."
        )

        st.divider()

        # -------------------------------------------------
        # Run AI assessment
        # -------------------------------------------------

        st.subheader("🤖 AI Assessment")

        st.write(
            "Initiate the assessment to run all six evaluation agents "
            "for the selected applicant."
        )

        if st.button(
            "🚀 Initiate Loan Assessment",
            type="primary",
            use_container_width=True
        ):

            with st.spinner(
                "BankFlow AI is running all assessment agents..."
            ):

                try:

                    from agents.loan_orchestrator import assess_loan

                    # Run all agents for the selected applicant
                    assessment = assess_loan(
                        selected_customer_id
                    )

                    # Extract AI recommendation
                    decision = assessment.get(
                        "final_decision",
                        {}
                    )

                    recommendation = get_decision_status(
                        decision
                    )

                    # Prepare persistence record
                    assessment_record = {

                        "customer_id": selected_customer_id,

                        "applicant_name": applicant_name,

                        "requested_amount": loan_amount,

                        "loan_tenure": tenure,

                        "ai_recommendation": recommendation,

                        "assessment_payload": assessment

                    }

                    # Save assessment to BigQuery
                    assessment_id = save_assessment_result(
                        assessment_record
                    )

                    # Update session state after successful save
                    st.session_state["assessment"] = assessment

                    st.session_state["loan_request"] = {
                        "amount": loan_amount,
                        "tenure": tenure
                    }

                    st.session_state["assessment_id"] = assessment_id

                    st.session_state["assessment_customer_id"] = (
                        selected_customer_id
                    )

                    st.success(
                        "Assessment completed and saved successfully!"
                    )

                    st.caption(
                        f"Assessment ID: {assessment_id}"
                    )

                except Exception as error:

                    st.error(
                        f"Assessment failed: {error}"
                    )

        # -------------------------------------------------
        # Assessment results
        # -------------------------------------------------

        if (
            "assessment" in st.session_state
            and st.session_state.get("assessment_customer_id")
                == selected_customer_id
        ):

            st.divider()

            st.subheader("📊 Loan Assessment Results")

            assessment = st.session_state["assessment"]

            loan_request = st.session_state.get(
                "loan_request",
                {}
            )

            if st.session_state.get("assessment_id"):

                st.caption(
                    f"Assessment ID: "
                    f"{st.session_state['assessment_id']}"
                )

            render_assessment_results(
                assessment=assessment,
                loan_request=loan_request
            )

    except Exception as error:

        st.error(
            f"Unable to load applicant: {error}"
        )


# =========================================================
# 10. CREDIT OFFICER DASHBOARD
# =========================================================

elif page == "Credit Officer Dashboard":

    st.header("Credit Officer Dashboard")

    st.caption(
        "Review AI-generated assessments, examine supporting evidence "
        "and record independent credit decisions."
    )

    # Restore assessment for selected applicant
    if (
        "assessment" not in st.session_state
        or st.session_state.get("assessment_customer_id")
            != selected_customer_id
    ):

        try:

            restored = restore_latest_assessment(
                selected_customer_id
            )

            if restored:

                st.info(
                    "Latest assessment for the selected applicant "
                    "restored from BigQuery."
                )

        except Exception as error:

            st.error(
                f"Unable to retrieve saved assessment: {error}"
            )

    # Display only the selected applicant's assessment
    if (
        "assessment" in st.session_state
        and st.session_state.get("assessment_customer_id")
            == selected_customer_id
    ):

        officer_applicant_name = selected_applicant_name

        render_officer_dashboard(
            assessment=st.session_state["assessment"],

            loan_request=st.session_state.get(
                "loan_request",
                {}
            ),

            applicant_name=officer_applicant_name
        )

    else:

        st.warning(
            "No assessment is available for this applicant. "
            "Please run an applicant assessment first."
        )


# =========================================================
# 11. ABOUT THE PLATFORM
# =========================================================

elif page == "About the Platform":

    st.header("About BankFlow AI")

    st.markdown(
        """
        BankFlow AI is a demonstration platform for AI-assisted
        personal loan assessment.

        The platform evaluates applicant information using multiple
        assessment agents and presents explainable recommendations
        to a human credit officer.

        ### Assessment Capabilities

        - KYC document verification
        - Credit risk assessment
        - Repayment history analysis
        - Fraud alert assessment
        - Salary slip verification
        - Bank statement analysis

        ### Technology Stack

        - Python
        - Streamlit
        - Google BigQuery
        - SQL
        - Rule-based assessment agents
        - Pandas

        ### Data Persistence

        Applicant assessment results and credit officer decisions
        are stored in Google BigQuery.

        ### Decision Governance

        The platform generates AI-assisted recommendations.
        Final loan approval remains under human credit officer control.

        ### Demonstration Disclaimer

        All applicant information used in this demonstration is synthetic.
        The application does not connect to live credit bureaus,
        government identity systems or production banking APIs.
        """
    )

    st.divider()

    st.subheader("Platform Principles")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.markdown("### 🔍")

        st.markdown("**Explainability**")

        st.caption(
            "Assessment findings and recommendation reasons "
            "are presented for review."
        )

    with col2:

        st.markdown("### 🛡️")

        st.markdown("**Governance**")

        st.caption(
            "AI recommendations remain advisory."
        )

    with col3:

        st.markdown("### 🗄️")

        st.markdown("**Persistence**")

        st.caption(
            "Assessment and officer decision records "
            "are stored in BigQuery."
        )

    st.divider()

    st.caption(
        "BankFlow AI | Personal Loan Assessment Demonstration"
    )
