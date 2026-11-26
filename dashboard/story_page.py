import streamlit as st


def render_story_page():
    """Render the two-act, executive-facing BankFlow AI approach story."""

    st.markdown(
        """
        <style>
        /* All classes are prefixed "story-" so they never clash with
           the header banner and cards defined in app.py */

        section.story-hero {
            position: relative;
            overflow: hidden;
            background:
                radial-gradient(420px 260px at 95% 0%, rgba(167, 139, 250, .30), transparent 70%),
                radial-gradient(380px 240px at 70% 120%, rgba(45, 212, 191, .22), transparent 70%),
                rgba(255, 255, 255, .66);
            -webkit-backdrop-filter: blur(16px) saturate(140%);
            backdrop-filter: blur(16px) saturate(140%);
            border: 1px solid rgba(255, 255, 255, .9);
            border-left: 6px solid #4f46e5;
            border-radius: 22px;
            padding: 32px 36px;
            margin: 4px 0 26px 0;
            box-shadow: 0 14px 36px rgba(31, 55, 120, .12);
        }

        section.story-hero .story-eyebrow {
            color: #2f5bea;
            font-size: 13px;
            font-weight: 800;
            margin-bottom: 10px;
        }

        section.story-hero h1 {
            color: #0f2747 !important;
            font-size: clamp(27px, 4vw, 38px) !important;
            line-height: 1.15 !important;
            margin: 0 0 12px 0 !important;
            letter-spacing: -0.03em;
        }

        section.story-hero p {
            color: #334a6b !important;
            font-size: 16px;
            line-height: 1.6;
            max-width: 850px;
            margin: 0;
        }

        div.story-act {
            display: inline-block;
            color: #ffffff !important;
            background: linear-gradient(135deg, #3b82f6, #6d5ce8);
            border-radius: 999px;
            padding: 6px 16px;
            font-size: 13px;
            font-weight: 700;
            margin: 8px 0 8px 0;
            box-shadow: 0 6px 16px rgba(79, 70, 229, .28);
        }

        p.story-sub {
            color: #4a5b78 !important;
            font-size: 15px;
            line-height: 1.6;
            margin: 0 0 18px 0;
        }

        .story-panel,
        .story-agent,
        .story-diagram,
        .story-source,
        .story-human,
        .story-outcome {
            -webkit-backdrop-filter: blur(16px) saturate(140%);
            backdrop-filter: blur(16px) saturate(140%);
            border: 1px solid rgba(255, 255, 255, .9);
            box-shadow: 0 10px 28px rgba(31, 55, 120, .10);
        }

        .story-panel {
            background: rgba(255, 255, 255, .64);
            border-radius: 18px;
            padding: 20px;
            height: 100%;
        }

        .story-panel h4 {
            color: #0f2747 !important;
            font-size: 16px !important;
            margin: 0 0 8px 0 !important;
        }

        .story-panel p {
            color: #4a5b78 !important;
            font-size: 13.5px;
            line-height: 1.55;
            margin: 0;
        }

        .story-panel .story-icon {
            width: 46px;
            height: 46px;
            border-radius: 14px;
            background: linear-gradient(135deg, #dbe7ff, #ece4ff);
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 22px;
            margin-bottom: 12px;
        }

        .story-kicker {
            color: #2f5bea;
            font-size: 12.5px;
            font-weight: 800;
        }

        .story-diagram {
            background: rgba(255, 255, 255, .52);
            border-radius: 22px;
            padding: 24px;
            margin: 8px 0 12px 0;
        }

        .story-source {
            background: rgba(255, 255, 255, .78);
            border-radius: 16px;
            padding: 15px 12px;
            text-align: center;
            min-height: 112px;
        }

        .story-source b {
            color: #0f2747;
            font-size: 14px;
            display: block;
            margin: 5px 0;
        }

        .story-source span {
            color: #4a5b78;
            font-size: 12px;
            line-height: 1.4;
        }

        .story-down {
            color: #4f46e5;
            text-align: center;
            font-size: 18px;
            font-weight: 800;
            line-height: 1.4;
            padding: 6px 3px;
        }

        .story-platform {
            background:
                radial-gradient(300px 160px at 90% 0%, rgba(167, 139, 250, .45), transparent 70%),
                linear-gradient(120deg, #0b1d3a 0%, #1a3a9c 60%, #3b6df0 100%);
            border-radius: 18px;
            padding: 20px;
            text-align: center;
            box-shadow: 0 14px 30px rgba(26, 58, 156, .28);
        }

        .story-platform b {
            color: #ffffff;
            font-size: 17px;
            letter-spacing: .2px;
        }

        .story-platform span {
            display: block;
            color: #d5e3ff;
            font-size: 13px;
            margin-top: 6px;
        }

        .story-layer {
            background: rgba(255, 255, 255, .78);
            border: 1px solid rgba(47, 91, 234, .16);
            border-radius: 12px;
            padding: 11px;
            color: #1d3a6b;
            text-align: center;
            font-size: 12.5px;
            font-weight: 700;
        }

        .story-agent {
            background: rgba(255, 255, 255, .64);
            border-radius: 18px;
            padding: 18px;
            min-height: 128px;
            margin-bottom: 14px;
        }

        .story-agent b {
            color: #0f2747;
            font-size: 14.5px;
        }

        .story-agent p {
            color: #4a5b78 !important;
            font-size: 12.5px;
            line-height: 1.5;
            margin: 6px 0 0 0;
        }

        .story-human {
            background: rgba(254, 243, 199, .72);
            border-left: 6px solid #f59e0b;
            border-radius: 18px;
            padding: 20px;
            text-align: center;
        }

        .story-human b {
            color: #7c4a0e;
            font-size: 16px;
        }

        .story-human p {
            color: #6b4f24 !important;
            font-size: 13.5px;
            margin: 6px 0 0 0;
        }

        .story-outcome {
            background:
                radial-gradient(360px 200px at 100% 0%, rgba(45, 212, 191, .25), transparent 70%),
                rgba(220, 252, 231, .62);
            border-left: 6px solid #14b8a6;
            border-radius: 20px;
            padding: 26px;
            margin-top: 8px;
        }

        .story-outcome h3 {
            color: #0f4f48 !important;
            margin: 4px 0 8px 0 !important;
        }

        .story-outcome p {
            color: #2f5a54 !important;
            margin: 0;
            line-height: 1.6;
        }

        .story-note {
            background: rgba(255, 255, 255, .62);
            -webkit-backdrop-filter: blur(12px);
            backdrop-filter: blur(12px);
            border: 1px solid rgba(255, 255, 255, .9);
            border-left: 4px solid #6d8bd6;
            border-radius: 12px;
            padding: 13px 16px;
            color: #3d4f6b;
            font-size: 12.5px;
            line-height: 1.6;
            margin: 14px 0;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    # Executive framing
    st.markdown(
        """
        <section class="story-hero">
            <div class="story-eyebrow">BankFlow AI · Personal Lending Point of View</div>
            <h1>From fragmented information to confident lending decisions</h1>
            <p>
                A two-part approach: first create a trusted foundation for lending data;
                then put coordinated AI assessment capabilities to work on that foundation,
                with the credit officer in control.
            </p>
        </section>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="story-act">Act 1 · Establish the data foundation</div>',
        unsafe_allow_html=True,
    )
    st.header("The Lakehouse: one view of the applicant")
    st.markdown(
        '<p class="story-sub">A loan application draws on information that lives in different places and formats. '
        'The first step is to bring those signals into a governed, accessible data foundation.</p>',
        unsafe_allow_html=True,
    )

    source_cols = st.columns(3)
    source_cards = [
        ("📄", "Unstructured documents", "KYC proofs, salary slips, bank statements and lending policy documents."),
        ("🗃️", "Structured bank data", "Applicant profiles, accounts, existing loans, transactions and repayment records."),
        ("🌐", "External data & services", "Credit bureau, registry and identity-verification signals, connected through APIs or controlled mock services."),
    ]
    for col, (icon, title, desc) in zip(source_cols, source_cards):
        with col:
            st.markdown(
                f'<div class="story-panel"><div class="story-icon">{icon}</div>'
                f'<h4>{title}</h4><p>{desc}</p></div>',
                unsafe_allow_html=True,
            )

    st.subheader("How the data foundation fits together")
    st.markdown(
        """
        <div class="story-diagram">
            <div class="story-kicker" style="text-align:center;margin-bottom:12px;">
                Target-state conceptual flow
            </div>
            <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:12px;">
                <div class="story-source"><div style="font-size:22px;">📄</div>
                    <b>Documents</b><span>Capture · extract · validate</span></div>
                <div class="story-source"><div style="font-size:22px;">🗃️</div>
                    <b>Bank systems</b><span>Ingest · standardise · reconcile</span></div>
                <div class="story-source"><div style="font-size:22px;">🌐</div>
                    <b>External services</b><span>Request · receive · normalise</span></div>
            </div>
            <div class="story-down">↓ &nbsp; INGESTION, VALIDATION & DATA STANDARDISATION &nbsp; ↓</div>
            <div class="story-platform">
                <b>GOOGLE BIGQUERY · LAKEHOUSE DATA FOUNDATION</b>
                <span>Consolidated, queryable lending information with traceable assessment records</span>
            </div>
            <div class="story-down">↓</div>
            <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:12px;">
                <div class="story-layer">Raw / source-aligned data</div>
                <div class="story-layer">Validated / standardised data</div>
                <div class="story-layer">Curated applicant view for assessment</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown(
        "**What this changes for the bank:** instead of asking an officer to collect and reconcile information "
        "from multiple systems manually, the solution aims to make relevant applicant information available "
        "in a consistent form for assessment."
    )
    st.markdown(
        '<div class="story-note"><b>Prototype boundary:</b> In the current BankFlow AI demo, BigQuery stores '
        'synthetic applicant data and assessment/decision records. The diagram above describes the broader '
        'target-state data flow; full document ingestion and live bank/API integrations are not implemented. '
        'CIBIL and CERSAI responses are simulated.</div>',
        unsafe_allow_html=True,
    )

    st.divider()

    # Act 2
    st.markdown(
        '<div class="story-act">Act 2 · Apply coordinated intelligence</div>',
        unsafe_allow_html=True,
    )
    st.header("Agentic AI: turn information into actionable assessment")
    st.markdown(
        '<p class="story-sub">With the data foundation in place, specialised assessment components can examine '
        'different dimensions of the application, surface exceptions and bring the evidence together for review.</p>',
        unsafe_allow_html=True,
    )

    agent_rows = [
        [
            ("🔐", "KYC verification", "Checks identity information and document-related indicators."),
            ("🚨", "Fraud assessment", "Highlights available fraud and inconsistency indicators."),
            ("🏠", "CERSAI registry", "Checks a simulated registry response for existing charges."),
        ],
        [
            ("📊", "Credit risk", "Evaluates available credit information, including the simulated bureau result."),
            ("💼", "Salary verification", "Reviews salary-related information and consistency."),
            ("📅", "Repayment history", "Examines recorded repayment behaviour and available history."),
        ],
        [
            ("🏦", "Bank statement", "Analyses available transaction and cash-flow information."),
        ],
    ]
    for row in agent_rows:
        cols = st.columns(3)
        for col, item in zip(cols, row):
            icon, title, desc = item
            with col:
                st.markdown(
                    f'<div class="story-agent"><div style="font-size:22px">{icon}</div>'
                    f'<b>{title}</b><p>{desc}</p></div>',
                    unsafe_allow_html=True,
                )

    st.subheader("From assessment to a governed decision")
    workflow = st.columns(4)
    flow = [
        ("01", "Retrieve", "Load the applicant's available records and verification signals."),
        ("02", "Assess", "Run the relevant checks and identify findings or exceptions."),
        ("03", "Explain", "Consolidate evidence, risk flags and a recommendation."),
        ("04", "Review", "Present the assessment to the authorised credit officer."),
    ]
    for col, (num, title, desc) in zip(workflow, flow):
        with col:
            st.markdown(
                f'<div class="story-panel"><div class="story-kicker">STEP {num}</div>'
                f'<h4 style="margin-top:7px">{title}</h4><p>{desc}</p></div>',
                unsafe_allow_html=True,
            )

    st.markdown('<div class="story-down">↓</div>', unsafe_allow_html=True)
    st.markdown(
        """
        <div class="story-human">
            <div style="font-size:24px;margin-bottom:5px;">👤</div>
            <b>Human-in-the-loop · Credit Officer</b>
            <p>Reviews the evidence, applies bank policy and records the final outcome.
            The system supports the decision; it does not replace the authorised approver.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="story-note"><b>Prototype boundary:</b> The working demo coordinates seven '
        'rule-based assessment components and displays their findings for officer review. '
        'It is not a fully autonomous LLM-agent system, and it does not connect to live CIBIL, '
        'CERSAI or government services. A production implementation would require approved integrations, '
        'policy retrieval, access controls, auditability and bank-specific governance.</div>',
        unsafe_allow_html=True,
    )

    st.divider()

    # Business value
    st.markdown(
        """
        <div class="story-outcome">
            <div class="story-kicker" style="color:#0f766e;">THE BUSINESS OUTCOME</div>
            <h3>A more consistent, explainable lending workflow</h3>
            <p>
                The lakehouse provides the information foundation. Coordinated assessment capabilities
                turn that information into reviewable findings. The credit officer remains accountable
                for the final decision.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.caption(
        "BankFlow AI | Personal Loan Assessment Point of View · "
        "Conceptual target-state architecture is distinguished from the current working prototype."
    )