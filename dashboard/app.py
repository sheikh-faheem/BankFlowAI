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
from dashboard.story_page import render_story_page
from dashboard.architecture_page import render_architecture_page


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

        @import url('https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap');

        :root {
            --bf-ink: #0f2747;
            --bf-muted: #5b6b86;
            --bf-line: rgba(255, 255, 255, .85);
            --bf-brand: #2f5bea;
            --bf-brand-dark: #1d3fb8;
            --bf-violet: #7c5cf0;
            --bf-teal: #14b8a6;
            --bf-glass: rgba(255, 255, 255, .62);
            --bf-radius: 18px;
            --bf-shadow: 0 1px 0 rgba(255,255,255,.9) inset,
                         0 10px 30px rgba(31, 55, 120, .10);
        }

        /* ---------- Base: mesh gradient + dot grid ---------- */

        html, body, .stApp, button, input, textarea, select {
            font-family: 'Manrope', 'Segoe UI', system-ui, sans-serif !important;
        }

        .stApp {
            background-color: #eaf0fd !important;
            background-image:
                radial-gradient(rgba(29, 63, 184, .09) 1px, transparent 1px),
                radial-gradient(900px 520px at 8% 8%, rgba(96, 165, 250, .45), transparent 65%),
                radial-gradient(800px 520px at 92% 12%, rgba(167, 139, 250, .40), transparent 65%),
                radial-gradient(900px 600px at 70% 95%, rgba(45, 212, 191, .30), transparent 65%),
                radial-gradient(700px 500px at 5% 90%, rgba(251, 191, 236, .30), transparent 65%) !important;
            background-size: 24px 24px, auto, auto, auto, auto !important;
            background-attachment: fixed !important;
            color: #1e293b !important;
        }

        header[data-testid="stHeader"] {
            background: transparent !important;
        }

        footer, #MainMenu {
            visibility: hidden;
        }

        .block-container {
            padding-top: 1.6rem;
            padding-bottom: 3rem;
            max-width: 1400px;
        }

        /* ---------- Typography ---------- */

        h1, h2, h3, h4, h5 {
            color: var(--bf-ink) !important;
            font-weight: 800 !important;
            letter-spacing: -0.02em;
        }

        h2 { font-size: 1.75rem !important; }
        h3 { font-size: 1.2rem !important; }

        p, span, label, li, div { color: inherit; }

        .stMarkdown,
        .stMarkdown p,
        .stCaption,
        [data-testid="stCaptionContainer"] {
            color: #4a5b78 !important;
            line-height: 1.6;
        }

        hr {
            border-color: rgba(47, 91, 234, .14) !important;
            margin: 1.6rem 0 !important;
        }

        /* ---------- Sidebar (light frosted glass) ---------- */

        section[data-testid="stSidebar"] {
            background: linear-gradient(180deg, rgba(255,255,255,.88) 0%, rgba(233,240,255,.88) 100%) !important;
            -webkit-backdrop-filter: blur(18px);
            backdrop-filter: blur(18px);
            border-right: 1px solid rgba(47, 91, 234, .12);
            box-shadow: 6px 0 28px rgba(31, 55, 120, .08);
        }

        section[data-testid="stSidebar"] h1,
        section[data-testid="stSidebar"] h2,
        section[data-testid="stSidebar"] h3 {
            color: var(--bf-ink) !important;
        }

        section[data-testid="stSidebar"] h3 {
            font-size: 1rem !important;
        }

        section[data-testid="stSidebar"] label {
            font-weight: 600 !important;
        }

        section[data-testid="stSidebar"] hr {
            border-color: rgba(47, 91, 234, .14) !important;
        }

        section[data-testid="stSidebar"] .bf-brand-name {
            color: var(--bf-ink) !important;
        }

        section[data-testid="stSidebar"] .bf-brand-sub {
            color: var(--bf-brand) !important;
        }

        /* navigation items: highlight the selected page */

        section[data-testid="stSidebar"] div[role="radiogroup"] > label {
            border-radius: 12px;
            padding: 8px 12px;
            width: 100%;
            border: 1px solid transparent;
            transition: background .15s ease;
        }

        section[data-testid="stSidebar"] div[role="radiogroup"] > label:hover {
            background: rgba(47, 91, 234, .07);
        }

        section[data-testid="stSidebar"] div[role="radiogroup"] > label:has(input:checked) {
            background: linear-gradient(135deg, rgba(59,130,246,.16), rgba(124,92,240,.16));
            border-color: rgba(47, 91, 234, .25);
        }

        section[data-testid="stSidebar"] div[role="radiogroup"] > label:has(input:checked) p {
            color: var(--bf-brand-dark) !important;
            font-weight: 800 !important;
        }

        /* ---------- Form fields ---------- */

        .stTextInput label,
        .stNumberInput label,
        .stSelectbox label,
        .stTextArea label,
        .stRadio label,
        .stCheckbox label {
            color: #2b3d5c !important;
            font-weight: 600 !important;
            font-size: 0.86rem !important;
        }

        .stTextInput input,
        .stNumberInput input,
        .stTextArea textarea {
            background-color: rgba(255, 255, 255, .9) !important;
            color: #1e293b !important;
            border: 1px solid #d3dcf0 !important;
            border-radius: 12px !important;
            transition: border-color .15s ease, box-shadow .15s ease;
        }

        .stTextInput input:focus,
        .stNumberInput input:focus,
        .stTextArea textarea:focus {
            border-color: var(--bf-brand) !important;
            box-shadow: 0 0 0 4px rgba(47, 91, 234, .16) !important;
        }

        .stTextInput input:disabled,
        .stNumberInput input:disabled {
            background-color: rgba(238, 243, 252, .85) !important;
            color: #334155 !important;
            -webkit-text-fill-color: #334155 !important;
            opacity: 1 !important;
            border-color: #e1e8f6 !important;
        }

        div[data-baseweb="select"] > div {
            background-color: rgba(255, 255, 255, .9) !important;
            border-color: #d3dcf0 !important;
            border-radius: 12px !important;
        }

        div[data-baseweb="select"] * {
            color: #1e293b !important;
        }

        /* ---------- Glass surfaces ---------- */

        div[data-testid="stVerticalBlockBorderWrapper"]:has(.bf-glass-marker),
        div[data-testid="stMetric"],
        div[data-testid="stExpander"],
        div[data-testid="stForm"],
        .bf-card {
            background: var(--bf-glass) !important;
            -webkit-backdrop-filter: blur(16px) saturate(140%);
            backdrop-filter: blur(16px) saturate(140%);
            border: 1px solid var(--bf-line) !important;
            border-radius: var(--bf-radius) !important;
            box-shadow: var(--bf-shadow);
        }

        div[data-testid="stVerticalBlockBorderWrapper"]:has(.bf-glass-marker) {
            padding: 1.1rem 1.2rem !important;
        }

        div[data-testid="stElementContainer"]:has(.bf-glass-marker) {
            display: none;
        }

        div[data-testid="stMetric"] {
            border-left: 4px solid var(--bf-brand) !important;
            padding: 18px 20px !important;
        }

        div[data-testid="stMetricLabel"] {
            color: var(--bf-muted) !important;
            font-weight: 600 !important;
        }

        div[data-testid="stMetricValue"] {
            color: var(--bf-ink) !important;
            font-weight: 800 !important;
        }

        div[data-testid="stExpander"] {
            margin-bottom: 10px;
            overflow: hidden;
        }

        div[data-testid="stExpander"] summary {
            font-weight: 700;
            padding: 6px 4px;
        }

        div[data-testid="stForm"] {
            padding: 1.5rem !important;
        }

        div[data-testid="stDataFrame"] {
            border: 1px solid var(--bf-line);
            border-radius: 14px;
            overflow: hidden;
            box-shadow: var(--bf-shadow);
        }

        div[data-testid="stAlert"] {
            border-radius: 14px !important;
            backdrop-filter: blur(8px);
        }

        /* ---------- Buttons ---------- */

        div.stButton > button,
        div.stFormSubmitButton > button {
            border-radius: 12px !important;
            font-weight: 700 !important;
            min-height: 48px;
            border: 1px solid #d3dcf0;
            background: rgba(255, 255, 255, .85);
            transition: transform .12s ease, box-shadow .12s ease;
        }

        div.stButton > button:hover,
        div.stFormSubmitButton > button:hover {
            box-shadow: 0 10px 22px rgba(47, 91, 234, .22);
            transform: translateY(-1px);
        }

        div.stButton > button[kind="primary"],
        div.stFormSubmitButton > button[kind="primary"] {
            background: linear-gradient(135deg, #3b82f6 0%, #4f46e5 55%, #7c5cf0 100%) !important;
            border: none !important;
            color: #ffffff !important;
            box-shadow: 0 8px 22px rgba(79, 70, 229, .35);
        }

        div.stButton > button[kind="primary"] *,
        div.stFormSubmitButton > button[kind="primary"] * {
            color: #ffffff !important;
        }

        /* ---------- Hero ---------- */

        .bf-hero {
            position: relative;
            overflow: hidden;
            background:
                radial-gradient(420px 260px at 90% 0%, rgba(167, 139, 250, .55), transparent 70%),
                radial-gradient(380px 240px at 60% 120%, rgba(45, 212, 191, .35), transparent 70%),
                linear-gradient(120deg, #0b1d3a 0%, #1a3a9c 55%, #3b6df0 100%);
            border-radius: 24px;
            padding: 34px 38px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 24px;
            box-shadow: 0 20px 44px rgba(26, 58, 156, .30);
            margin-bottom: 1.4rem;
            border: 1px solid rgba(255, 255, 255, .18);
        }

        .bf-hero > * {
            position: relative;
            z-index: 1;
        }

        .bf-hero-title {
            color: #ffffff !important;
            font-size: 2.3rem;
            font-weight: 800;
            letter-spacing: -0.03em;
            margin: 0 0 8px 0;
        }

        .bf-hero-sub {
            color: #e0eaff !important;
            font-size: 1.05rem;
            font-weight: 700;
            margin: 0 0 4px 0;
        }

        .bf-hero-tag {
            color: #b4c9f5 !important;
            font-size: .92rem;
            margin: 0;
        }

        .bf-badge {
            background: rgba(255, 255, 255, .14);
            -webkit-backdrop-filter: blur(10px);
            backdrop-filter: blur(10px);
            border: 1px solid rgba(255, 255, 255, .32);
            border-radius: 999px;
            padding: 10px 20px;
            color: #ffffff !important;
            font-weight: 700;
            font-size: .8rem;
            white-space: nowrap;
        }

        .bf-badge::before {
            content: "";
            display: inline-block;
            width: 8px;
            height: 8px;
            border-radius: 50%;
            background: #34d399;
            box-shadow: 0 0 10px #34d399;
            margin-right: 8px;
        }

        .bf-brand {
            padding: 4px 2px 2px 2px;
        }

        .bf-brand-name {
            font-size: 1.35rem;
            font-weight: 800;
            letter-spacing: -0.02em;
        }

        .bf-brand-sub {
            font-size: .78rem;
            font-weight: 600;
            margin-top: 2px;
        }

        /* ---------- Info cards ---------- */

        .bf-card {
            padding: 22px;
            height: 100%;
        }

        .bf-card-icon {
            width: 48px;
            height: 48px;
            border-radius: 14px;
            background: linear-gradient(135deg, #dbe7ff, #ece4ff);
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.4rem;
            margin-bottom: 12px;
        }

        .bf-card-title {
            font-weight: 800;
            color: var(--bf-ink) !important;
            font-size: 1.05rem;
            margin-bottom: 4px;
        }

        .bf-card-text {
            color: #4a5b78 !important;
            font-size: .92rem;
            line-height: 1.55;
        }

        /* ---------- Visibility fixes (higher specificity) ---------- */

        .bf-hero p.bf-hero-title {
            color: #ffffff !important;
            font-size: 2.3rem;
            line-height: 1.15;
        }

        .bf-hero p.bf-hero-sub {
            color: #e6eeff !important;
        }

        .bf-hero p.bf-hero-tag {
            color: #c3d4f7 !important;
        }

        .bf-hero div.bf-badge {
            color: #ffffff !important;
        }

        /* ---------- Input boxes: one clean border, no hint overlap ---------- */

        div[data-baseweb="input"],
        div[data-baseweb="textarea"] {
            background: rgba(255, 255, 255, .92) !important;
            border: 1px solid #d3dcf0 !important;
            border-radius: 12px !important;
            transition: border-color .15s ease, box-shadow .15s ease;
        }

        div[data-baseweb="input"]:focus-within,
        div[data-baseweb="textarea"]:focus-within {
            border-color: var(--bf-brand) !important;
            box-shadow: 0 0 0 4px rgba(47, 91, 234, .16) !important;
        }

        div[data-baseweb="input"] > div,
        div[data-baseweb="base-input"],
        div[data-baseweb="textarea"] > div {
            background: transparent !important;
            border: none !important;
            box-shadow: none !important;
        }

        .stTextInput input,
        .stNumberInput input,
        .stTextArea textarea {
            border: none !important;
            box-shadow: none !important;
            background: transparent !important;
        }

        .stTextInput:has(input:disabled) div[data-baseweb="input"],
        .stNumberInput:has(input:disabled) div[data-baseweb="input"] {
            background: rgba(238, 243, 252, .9) !important;
            border-color: #e1e8f6 !important;
        }

        /* hide the "Press Enter to submit form" hint */
        div[data-testid="InputInstructions"] {
            display: none !important;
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


def glass_marker():

    """Invisible marker so CSS can give a bordered container a glass look."""

    st.markdown(
        '<div class="bf-glass-marker"></div>',
        unsafe_allow_html=True
    )


def render_info_card(icon, title, text):

    """Reusable card used on the About page."""

    st.markdown(
        f"""
        <div class="bf-card">
            <div class="bf-card-icon">{icon}</div>
            <div class="bf-card-title">{title}</div>
            <div class="bf-card-text">{text}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


# =========================================================
# 6. APPLICATION HEADER
# =========================================================

st.markdown(
    """
    <div class="bf-hero">
        <div>
            <p class="bf-hero-title">🏦 BankFlow AI</p>
            <p class="bf-hero-sub">
                AI-Powered Personal Loan Assessment Platform
            </p>
            <p class="bf-hero-tag">
                Intelligent assessment. Explainable recommendations.
                Human-controlled approvals.
            </p>
        </div>
        <div class="bf-badge">DEMONSTRATION ENVIRONMENT</div>
    </div>
    """,
    unsafe_allow_html=True
)


# =========================================================
# 7. SIDEBAR AND APPLICANT SELECTION
# =========================================================

st.sidebar.markdown(
    """
    <div class="bf-brand">
        <div class="bf-brand-name">🏦 BankFlow AI</div>
        <div class="bf-brand-sub">PERSONAL LOAN PLATFORM</div>
    </div>
    """,
    unsafe_allow_html=True
)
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
        "Two-Act Story",
        "Solution Architecture",
        "About the Platform",
        "Frequently Asked Questions",
        "Contact Us"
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
    "Powered by Python, Streamlit and Google BigQuery  \nUI build: v9"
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

        with st.container(border=True):
            glass_marker()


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

        # -------------------------------------------------
        # Loan request
        # -------------------------------------------------

        with st.container(border=True):
            glass_marker()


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

        # -------------------------------------------------
        # Run AI assessment
        # -------------------------------------------------

        with st.container(border=True):
            glass_marker()


            st.subheader("🤖 AI Assessment")

            st.write(
                "Initiate the assessment to run all six evaluation agents "
                "for the selected applicant."
            )

            run_assessment = st.button(
                "🚀 Initiate Loan Assessment",
                type="primary",
                use_container_width=True
            )

        if run_assessment:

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
# 11. TWO-ACT STORY
# =========================================================

elif page == "Two-Act Story":

    render_story_page()


# =========================================================
# 12. SOLUTION ARCHITECTURE
# =========================================================

elif page == "Solution Architecture":

    render_architecture_page()


# =========================================================
# 12. ABOUT THE PLATFORM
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
        """
    )

    st.divider()

    about_col1, about_col2 = st.columns(2)

    with about_col1:

        with st.container(border=True):
            glass_marker()


            st.markdown(
                """
                ### Assessment Capabilities

                - KYC document verification
                - Credit risk assessment
                - Repayment history analysis
                - Fraud alert assessment
                - Salary slip verification
                - Bank statement analysis
                """
            )

        with st.container(border=True):
            glass_marker()


            st.markdown(
                """
                ### Data Persistence

                Applicant assessment results and credit officer decisions
                are stored in Google BigQuery.
                """
            )

    with about_col2:

        with st.container(border=True):
            glass_marker()


            st.markdown(
                """
                ### Technology Stack

                - Python
                - Streamlit
                - Google BigQuery
                - SQL
                - Rule-based assessment agents
                - Pandas
                """
            )

        with st.container(border=True):
            glass_marker()


            st.markdown(
                """
                ### Decision Governance

                The platform generates AI-assisted recommendations.
                Final loan approval remains under human credit officer control.
                """
            )

    st.info(
        "**Demonstration Disclaimer:** All applicant information used in "
        "this demonstration is synthetic. The application does not connect "
        "to live credit bureaus, government identity systems or production "
        "banking APIs."
    )

    st.divider()

    st.subheader("Platform Principles")

    col1, col2, col3 = st.columns(3)

    with col1:

        render_info_card(
            "🔍",
            "Explainability",
            "Assessment findings and recommendation reasons "
            "are presented for review."
        )

    with col2:

        render_info_card(
            "🛡️",
            "Governance",
            "AI recommendations remain advisory."
        )

    with col3:

        render_info_card(
            "🗄️",
            "Persistence",
            "Assessment and officer decision records "
            "are stored in BigQuery."
        )

    st.divider()

    st.caption(
        "BankFlow AI | Personal Loan Assessment Demonstration"
    )

# =========================================================
# 13. FREQUENTLY ASKED QUESTIONS
# =========================================================

elif page == "Frequently Asked Questions":

    st.header("Frequently Asked Questions")
    st.caption(
        "Learn how the BankFlow AI personal loan assessment demonstration works."
    )

    faq_items = [
        (
            "What is BankFlow AI?",
            "BankFlow AI is a demonstration platform for AI-assisted personal loan "
            "assessment. It runs multiple assessment components, presents the "
            "findings and recommendation, and allows a credit officer to record "
            "an independent decision."
        ),
        (
            "What checks are included in an assessment?",
            "The demonstration includes KYC document verification, fraud alert "
            "assessment, CERSAI registry checks, credit risk assessment, salary "
            "verification, repayment history analysis and bank statement analysis."
        ),
        (
            "Does the platform connect to live CIBIL or CERSAI services?",
            "No. CIBIL and CERSAI responses are simulated for this demonstration. "
            "They are not live integrations with credit bureaus, government "
            "registries or production banking systems."
        ),
        (
            "Where is applicant assessment information stored?",
            "Applicant assessment results and credit officer decisions are stored "
            "in Google BigQuery. The application can retrieve the latest saved "
            "assessment for the selected applicant."
        ),
        (
            "Does the AI make the final loan approval decision?",
            "No. The system generates an AI-assisted recommendation. A human "
            "credit officer reviews the assessment and records the final decision "
            "in the Credit Officer Dashboard."
        ),
        (
            "Can I assess a different applicant?",
            "Yes. Use the Select Applicant dropdown in the sidebar. The dashboard "
            "loads the selected applicant's information and keeps assessment "
            "results associated with the correct applicant."
        ),
        (
            "Are the applicants and records real?",
            "No. Applicant information in this demonstration is synthetic and is "
            "provided only to illustrate the assessment workflow."
        ),
        (
            "Does the requested loan amount affect the current risk calculation?",
            "The requested amount and tenure are captured in the demonstration. "
            "The current assessment agents do not yet use these values in their "
            "risk calculations."
        ),
        (
            "Is BankFlow AI ready for production lending decisions?",
            "No. This is a demonstration environment, not a production lending "
            "system. It does not replace a bank's policies, verified data sources, "
            "security controls, compliance checks or credit approval process."
        ),
    ]

    for question, answer in faq_items:
        with st.expander(question):
            st.write(answer)

    st.divider()
    st.info(
        "This page describes the current demonstration. Simulated checks and "
        "synthetic records should not be interpreted as real-world verification "
        "or credit bureau results."
    )


# =========================================================
# 14. CONTACT US
# =========================================================

elif page == "Contact Us":

    st.header("Contact Us")
    st.caption(
        "Have a question or feedback about the BankFlow AI demonstration? "
        "Use the form below."
    )

    st.markdown(
        """
        **BankFlow AI – Personal Loan Assessment Demonstration**

        This is a prototype created to demonstrate an AI-assisted loan assessment
        workflow, explainable assessment findings and human-controlled decisions.
        """
    )

    st.divider()
    st.subheader("Send feedback")

    with st.form("bankflow_contact_form", clear_on_submit=True):
        contact_name = st.text_input("Your name")
        contact_email = st.text_input("Email address")
        contact_subject = st.selectbox(
            "What is your message about?",
            [
                "General enquiry",
                "Platform feedback",
                "Technical issue",
                "Other"
            ]
        )
        contact_message = st.text_area(
            "Message",
            placeholder="Write your question or feedback here...",
            height=150
        )

        submitted = st.form_submit_button(
            "Submit feedback",
            type="primary",
            use_container_width=True
        )

    if submitted:
        if not contact_name.strip() or not contact_email.strip() or not contact_message.strip():
            st.warning("Please complete your name, email address and message.")
        elif "@" not in contact_email or "." not in contact_email.rsplit("@", 1)[-1]:
            st.warning("Please enter a valid email address.")
        else:
            st.success(
                "Thank you for your feedback. The form has been validated in this "
                "demonstration, but no email has been sent or message stored."
            )

    st.caption(
        "Demo limitation: this contact form is a front-end demonstration only. "
        "It is not connected to an email service or support ticket system."
    )

    st.divider()
    st.markdown(
        "**BankFlow AI**  \n        Personal Loan Assessment Demonstration"
    )