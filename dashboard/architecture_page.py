import streamlit as st
from pathlib import Path


def render_architecture_page():
    """Render BankFlow AI's functional and technical solution architecture."""

    st.markdown("""
    <style>
    /* Hero */
    div.arch-hero{
        position:relative;overflow:hidden;
        padding:1.7rem 1.9rem;border-radius:22px;margin-bottom:1.4rem;
        background:
            radial-gradient(420px 260px at 95% 0%,rgba(167,139,250,.30),transparent 70%),
            radial-gradient(380px 240px at 70% 120%,rgba(45,212,191,.22),transparent 70%),
            rgba(255,255,255,.66);
        -webkit-backdrop-filter:blur(16px) saturate(140%);backdrop-filter:blur(16px) saturate(140%);
        border:1px solid rgba(255,255,255,.9);border-left:6px solid #4f46e5;
        box-shadow:0 14px 36px rgba(31,55,120,.12)
    }
    div.arch-hero h1{color:#0f2747 !important;margin:0 0 .5rem;letter-spacing:-0.03em;font-size:clamp(26px,3.6vw,36px) !important}
    div.arch-hero p{color:#334a6b !important;margin:0;font-size:1rem;line-height:1.6}

    /* Shared glass surface */
    .arch-card,.arch-step,.arch-layer,.arch-agent{
        background:rgba(255,255,255,.64);
        -webkit-backdrop-filter:blur(16px) saturate(140%);backdrop-filter:blur(16px) saturate(140%);
        border:1px solid rgba(255,255,255,.9);
        box-shadow:0 10px 28px rgba(31,55,120,.10)
    }

    /* Cards */
    .arch-card{border-radius:18px;padding:1.05rem 1.2rem;height:100%}
    .arch-card h4{margin:0 0 .4rem;font-size:1.02rem;color:#0f2747 !important}
    .arch-card p{margin:0;font-size:.88rem;line-height:1.55;color:#4a5b78 !important}
    .arch-card b{color:#1d3a6b}

    /* Workflow steps */
    .arch-step{border-radius:16px;padding:.95rem 1.1rem;text-align:center}
    .arch-step strong{display:block;margin-bottom:.3rem;color:#0f2747}
    .arch-step span{font-size:.88rem;color:#4a5b78;line-height:1.5}
    .arch-arrow{text-align:center;font-size:1.2rem;color:#4f46e5;line-height:1.45;font-weight:800}

    /* Notes */
    .arch-note{
        border:1px solid rgba(255,255,255,.9);border-left:5px solid #f59e0b;
        padding:.85rem 1.1rem;background:rgba(254,243,199,.72);
        -webkit-backdrop-filter:blur(12px);backdrop-filter:blur(12px);
        border-radius:14px;font-size:.9rem;line-height:1.6;color:#5b4318
    }

    /* Status pills */
    .arch-status{
        display:inline-block;border-radius:999px;padding:.22rem .7rem;
        font-size:.72rem;font-weight:700;margin:0 .35rem .4rem 0;
        background:#dcfce7;color:#166534
    }
    .arch-target{background:#dbeafe;color:#1e40af}
    .arch-sim{background:#fef3c7;color:#92400e}

    /* Layers */
    .arch-layer{
        border-radius:18px;padding:1.05rem 1.25rem;margin:.4rem 0;
        border-left:5px solid #4f46e5
    }
    .arch-layer h4{margin:0 0 .4rem;font-size:1.02rem;color:#0f2747 !important}
    .arch-layer p{margin:0 0 .5rem;font-size:.88rem;line-height:1.6;color:#4a5b78 !important}
    .arch-layer b{color:#1d3a6b}
    .arch-layer .arch-meta{
        font-size:.78rem;font-weight:800;margin-bottom:.4rem;display:block;color:#2f5bea
    }
    .arch-down{text-align:center;font-size:1.2rem;line-height:1.3;color:#4f46e5;font-weight:800}

    /* Agent mini cards */
    .arch-agent{border-radius:14px;padding:.7rem .85rem;text-align:center;font-size:.84rem;height:100%;color:#334a6b}
    </style>
    <div class="arch-hero">
      <h1>Solution Design &amp; Technical Architecture</h1>
      <p>End-to-end architecture for BankFlow AI: data sources, ingestion, BigQuery lakehouse, assessment components, tools and APIs, user experience and governance.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### 1. Technical architecture overview")
    st.caption(
        "This view separates the working prototype from proposed target-state capabilities. "
        "It shows how information moves from the user-facing application through the data and assessment layers."
    )

    # Layer 1: user-facing channels
    st.markdown("""
    <div class="arch-layer">
      <span class="arch-meta">LAYER 1 · PRESENTATION</span>
      <h4>Streamlit application UI</h4>
      <p><b>Applicant Assessment</b> – applicant selection and loan information &nbsp; | &nbsp;
      <b>Assessment Results</b> – component findings and recommendation &nbsp; | &nbsp;
      <b>Credit Officer Dashboard</b> – review, final decision and decision history</p>
      <span class="arch-status">IMPLEMENTED IN DEMO</span>
    </div>
    <div class="arch-down">↓</div>
    <div class="arch-layer">
      <span class="arch-meta">LAYER 2 · DATA SOURCES</span>
      <h4>Internal, applicant and external information</h4>
      <p><b>Current demo:</b> synthetic applicant profiles and related records held in BigQuery; applicant-entered assessment information; simulated CIBIL bureau and CERSAI registry responses.<br>
      <b>Target-state bank sources:</b> loan application forms, KYC/identity documents, salary slips, bank statements, repayment/loan history, policy documents and verified bureau/registry services.</p>
      <span class="arch-status">SYNTHETIC DATA IN DEMO</span>
      <span class="arch-status arch-target">ADDITIONAL SOURCES ARE TARGET STATE</span>
    </div>
    <div class="arch-down">↓</div>
    <div class="arch-layer">
      <span class="arch-meta">LAYER 3 · INGESTION &amp; DATA PREPARATION</span>
      <h4>Collect · validate · standardise · make available</h4>
      <p><b>Current demo:</b> the Streamlit/Python application retrieves applicant and related records from BigQuery and passes available data to assessment components. Assessment and officer-decision outputs are written back to BigQuery.<br>
      <b>Target-state extension:</b> secure connectors, document upload/OCR, schema validation, data-quality checks, source metadata, transformation and scheduled/event-driven ingestion.</p>
      <span class="arch-status">APPLICATION-LEVEL DATA ACCESS IMPLEMENTED</span>
      <span class="arch-status arch-target">FULL INGESTION PIPELINE NOT IMPLEMENTED</span>
    </div>
    <div class="arch-down">↓</div>
    <div class="arch-layer">
      <span class="arch-meta">LAYER 4 · LAKEHOUSE / CENTRAL DATA LAYER</span>
      <h4>Google BigQuery · BankFlow AI data store</h4>
      <p>Stores synthetic applicant records and related lending data; persists assessment results and credit-officer decisions for retrieval and decision-history review. In a target-state lakehouse, separate raw, validated and curated data zones would support lineage, quality controls and analytics.</p>
      <span class="arch-status">BIGQUERY STORAGE &amp; PERSISTENCE IMPLEMENTED</span>
      <span class="arch-status arch-target">FULL MULTI-ZONE LAKEHOUSE DESIGN IS TARGET STATE</span>
    </div>
    <div class="arch-down">↓</div>
    <div class="arch-layer">
      <span class="arch-meta">LAYER 5 · ORCHESTRATION, ASSESSMENT &amp; INTEGRATION</span>
      <h4>Python loan orchestrator · seven focused assessment components</h4>
      <p>Coordinates KYC, Fraud, CERSAI, Credit Risk, Salary Verification, Repayment History and Bank Statement checks; invokes decision logic to consolidate findings. Mock CIBIL and CERSAI services provide simulated external-check responses.</p>
      <span class="arch-status">RULE-BASED COMPONENTS IMPLEMENTED</span>
      <span class="arch-status arch-sim">CIBIL / CERSAI SIMULATED</span>
    </div>
    <div class="arch-down">↓</div>
    <div class="arch-layer">
      <span class="arch-meta">LAYER 6 · DECISION, HUMAN CONTROL &amp; GOVERNANCE</span>
      <h4>Recommendation → credit officer review → recorded outcome</h4>
      <p>The system presents assessment findings and a recommendation. A credit officer makes the final choice: Approved, Rejected or Further Review Required. The assessment and officer decision are saved for traceability.</p>
      <span class="arch-status">HUMAN-IN-THE-LOOP IMPLEMENTED</span>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### 2. Data sources and ingestion detail")
    source_col, ingest_col = st.columns(2)
    with source_col:
        st.markdown("""
        <div class="arch-card">
          <h4>Data source catalogue</h4>
          <p><b>Applicant / channel data</b><br>Applicant profile and loan assessment information entered or selected in the demo.</p><br>
          <p><b>Internal lending data</b><br>Synthetic applicant and related records stored in BigQuery.</p><br>
          <p><b>External verification</b><br>Mock CIBIL credit-bureau snapshot and mock CERSAI registry response.</p><br>
          <p><b>Potential bank sources</b><br>KYC files, salary slips, bank statements, policy circulars and repayment systems (target state).</p>
        </div>
        """, unsafe_allow_html=True)
    with ingest_col:
        st.markdown("""
        <div class="arch-card">
          <h4>Ingestion and preparation path</h4>
          <p><b>1 · Capture / retrieve</b><br>Streamlit captures the user workflow; Python retrieves selected applicant data from BigQuery.</p><br>
          <p><b>2 · Validate / prepare</b><br>Available fields are passed to the relevant assessment components for checks.</p><br>
          <p><b>3 · Assess / consolidate</b><br>Orchestration and decision logic combine the component findings.</p><br>
          <p><b>4 · Persist</b><br>Assessment results and officer decisions are written to BigQuery.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div class="arch-note"><b>Important implementation distinction:</b> the current prototype uses application-level retrieval and persistence. It does not yet include a production ETL/ELT pipeline, automated document ingestion/OCR, or separate raw/validated/curated BigQuery zones. Those are shown as target-state design extensions, not completed features.</div>
    """, unsafe_allow_html=True)

    st.markdown("### 3. Assessment components and agent responsibilities")
    st.caption(
        "The prototype uses seven focused, rule-based assessment components coordinated by a Python orchestrator. "
        "They are presented as agents by responsibility, but are not autonomous LLM agents."
    )
    agents = [
        ("KYC Agent", "Checks identity/KYC-related applicant information."),
        ("Fraud Agent", "Flags configured fraud indicators in the available demo data."),
        ("CERSAI Check", "Returns a simulated registry-check result; no live registry connection."),
        ("Credit Risk Agent", "Evaluates credit-risk information, including the simulated CIBIL bureau snapshot."),
        ("Salary Verification Agent", "Checks available salary and income information."),
        ("Repayment Agent", "Evaluates available repayment history and handles insufficient history."),
        ("Bank Statement Agent", "Reviews available bank-statement indicators in the demo data."),
    ]
    cols = st.columns(2)
    for i, (name, detail) in enumerate(agents):
        with cols[i % 2]:
            st.markdown(
                f'<div class="arch-card"><span class="arch-status">IMPLEMENTED IN DEMO</span><h4>{name}</h4><p>{detail}</p></div>',
                unsafe_allow_html=True,
            )

    st.markdown("### 4. Tools, APIs and application services")
    tool_data = [
        ("Streamlit", "Presentation layer for applicant assessment, results and credit-officer dashboard.", "Implemented"),
        ("Python", "Application logic, assessment orchestration and decision consolidation.", "Implemented"),
        ("Google BigQuery", "Central data store for synthetic applicant records, assessments and officer decisions.", "Implemented"),
        ("Mock CIBIL service", "Returns a simulated credit-bureau snapshot for the credit-risk assessment.", "Simulated"),
        ("Mock CERSAI service", "Returns a simulated registry-check response.", "Simulated"),
        ("Live bank / bureau / government APIs", "Would connect verified bank systems and external services after approvals and integration.", "Not implemented"),
        ("Document OCR / ingestion services", "Would extract and validate fields from uploaded KYC, salary and bank documents.", "Target state"),
    ]
    st.dataframe(
        [{"Tool / service": a, "Role in solution": b, "Status": c} for a, b, c in tool_data],
        use_container_width=True,
        hide_index=True,
    )

    st.markdown("### 5. Functional lending workflow")
    st.caption("The business process and hand-offs supported by the technical layers above.")
    workflow = [
        ("01 · Apply", "Applicant details, requested loan information and available supporting data enter the demo."),
        ("02 · Consolidate", "Applicant and related synthetic records are retrieved from the BigQuery data layer."),
        ("03 · Assess", "The orchestrator runs seven focused assessment components and collects their findings."),
        ("04 · Recommend", "Decision logic consolidates results, risk flags and reasons into an assessment outcome."),
        ("05 · Human review", "A credit officer reviews the evidence and records the final decision."),
        ("06 · Record", "Assessment results and the officer's decision are persisted for later retrieval and review."),
    ]
    for i, (heading, detail) in enumerate(workflow):
        st.markdown(
            f'<div class="arch-step"><strong>{heading}</strong><span>{detail}</span></div>',
            unsafe_allow_html=True,
        )
        if i < len(workflow) - 1:
            st.markdown('<div class="arch-arrow">↓</div>', unsafe_allow_html=True)

    st.markdown("### 6. Human-in-the-loop decision control")
    c1, c2, c3 = st.columns(3)
    for col, heading, detail in [
        (c1, "Assessment recommendation", "The system presents component findings, risk indicators and an overall assessment for review."),
        (c2, "Credit officer review", "The officer examines the available evidence and chooses Approved, Rejected or Further Review Required."),
        (c3, "Decision record", "The officer decision and assessment are saved in BigQuery and can be retrieved in the demo."),
    ]:
        with col:
            st.markdown(f'<div class="arch-card"><h4>{heading}</h4><p>{detail}</p></div>', unsafe_allow_html=True)

    st.markdown("### 7. Governance, controls and implementation boundaries")
    controls = [
        ("Human accountability", "The AI assessment is advisory. The credit officer retains final decision authority."),
        ("Explainability", "Assessment components provide individual findings that can be reviewed before a decision."),
        ("Data boundary", "The demonstration uses synthetic applicant data, not real customer information."),
        ("External-service boundary", "CIBIL and CERSAI responses are simulated; no live bureau or government systems are called."),
        ("Auditability", "Assessment and officer-decision records are persisted for retrieval and decision-history review."),
        ("Security and compliance", "Production-grade access controls, encryption policies, regulatory validation and bank security approvals are outside this demo scope."),
        ("Model/agent boundary", "The current checks are rule-based components; no autonomous LLM agent execution is implemented."),
    ]
    for title, detail in controls:
        st.markdown(f"- **{title}:** {detail}")

    st.markdown("""
    <div class="arch-note"><b>Scope transparency:</b> This page documents the working demo architecture and clearly labels proposed extensions.
    Automated ingestion of real documents, live external integrations, production security/compliance controls, a full multi-zone lakehouse and autonomous LLM-based agents are not implemented in this prototype.
    These capabilities would require separate design, integration, validation and bank governance approval.</div>
    """, unsafe_allow_html=True)

    st.markdown("### 8. Architecture capability status")
    status_rows = [
        ("Streamlit applicant and officer UI", "Implemented"),
        ("Synthetic applicant and related data", "Implemented"),
        ("Application-level data retrieval and preparation", "Implemented"),
        ("Automated document ingestion / OCR pipeline", "Not implemented"),
        ("BigQuery storage and assessment/decision persistence", "Implemented"),
        ("Separate raw / validated / curated lakehouse zones", "Target state"),
        ("Seven rule-based assessment components", "Implemented"),
        ("Python orchestration and decision logic", "Implemented"),
        ("CIBIL / CERSAI external checks", "Simulated"),
        ("Human credit-officer final decision", "Implemented"),
        ("Live bank / bureau / government integrations", "Not implemented"),
        ("Autonomous LLM agent execution", "Not implemented"),
        ("Production security and compliance controls", "Not implemented"),
    ]
    st.dataframe(
        [{"Architecture capability": name, "Current demo status": status} for name, status in status_rows],
        use_container_width=True,
        hide_index=True,
    )


    # ---------------------------------------------------------
    # 9. Reference-aligned Agentic + Data Platform Architecture
    # ---------------------------------------------------------
    st.markdown("---")
    st.markdown("### 9. Reference-aligned Agentic + Data Platform Architecture")
    st.caption(
        "This view maps the assignment's reference architecture to BankFlow AI. "
        "It connects business capabilities with the technical services that support them."
    )

    # Optional functional workflow diagram supplied for this assignment.
    diagram_path = Path(__file__).parent / "assets" / "bankflow_functional_architecture.png"
    if diagram_path.exists():
        st.markdown("#### Diagram 1 – End-to-end functional loan workflow")
        st.image(
            str(diagram_path),
            caption="Applicant intake → assessment → human credit-officer decision → BigQuery audit record",
            use_container_width=True,
        )
    else:
        st.info(
            "To display your functional workflow diagram here, create "
            "'dashboard/assets/' and place the supplied image there as "
            "'bankflow_functional_architecture.png'."
        )

    st.markdown("#### Diagram 2 – Reference-aligned technical and agentic layers")
    st.caption(
        "Green status labels indicate capabilities present in the prototype; blue labels indicate "
        "proposed target-state extensions. The diagram is intentionally honest about what is not yet built."
    )

    reference_layers = [
        (
            "01 · EXPERIENCE / PRESENTATION",
            "Streamlit Applicant Assessment · Assessment Results · Credit Officer Dashboard",
            "Business capability: applicant interaction, assessment visibility and officer decision interface.",
            "Implemented in demo",
            "done",
        ),
        (
            "02 · APPLICATION & WORKFLOW SERVICES",
            "Python application logic · Loan orchestrator · Decision engine · BigQuery client",
            "Business capability: coordinate the loan journey, invoke checks and consolidate assessment outcomes.",
            "Implemented in demo",
            "done",
        ),
        (
            "03 · AGENT CONTEXT, SESSION & MEMORY",
            "Applicant context · Assessment session · Persistent decision history",
            "Business capability: keep relevant applicant and assessment information available across workflow steps. "
            "Dedicated semantic memory and cross-session agent memory are future extensions.",
            "Partially implemented / target-state extension",
            "target",
        ),
        (
            "04 · AGENT KNOWLEDGE & POLICY",
            "Potential policy-document repository · Retrieval / search · Knowledge base (RAG)",
            "Business capability: retrieve applicable lending policies and explain assessment findings. "
            "A dedicated policy knowledge base and RAG pipeline are not implemented in this prototype.",
            "Target state – not implemented",
            "target",
        ),
        (
            "05 · AGENT TOOLS & ASSESSMENT SERVICES",
            "KYC · Fraud · CERSAI · Credit Risk · Salary · Repayment · Bank Statement components",
            "Business capability: run specialised checks. Python coordinates rule-based components; "
            "mock CIBIL and CERSAI services simulate external verification.",
            "Rule-based components implemented; external services simulated",
            "sim",
        ),
        (
            "06 · DATA PLATFORM / LAKEHOUSE",
            "Google BigQuery · Synthetic applicant data · Assessment records · Officer decision records",
            "Business capability: centralise demo data and persist assessment and decision outcomes. "
            "Separate raw, validated and curated zones are a proposed lakehouse enhancement.",
            "BigQuery persistence implemented; multi-zone design is target state",
            "done",
        ),
        (
            "07 · SOURCE SYSTEMS & INGESTION",
            "Current: synthetic BigQuery records and applicant-entered information. "
            "Target: core banking, KYC documents, salary slips, statements, repayment systems and verified APIs.",
            "Business capability: bring structured and unstructured information into a governed data platform. "
            "The current prototype uses application-level retrieval; a full ETL/ELT and document-ingestion pipeline is not built.",
            "Application-level access implemented; full ingestion target state",
            "target",
        ),
        (
            "08 · HUMAN CONTROL, FEEDBACK & GOVERNANCE",
            "Credit officer review · Approved / Rejected / Further Review Required · Decision history · Explainability",
            "Business capability: retain human accountability, trace decisions and support review. "
            "Formal feedback learning, model monitoring and agent lifecycle management are future extensions.",
            "Human review and decision records implemented; advanced monitoring target state",
            "done",
        ),
    ]

    for heading, technology, capability, status, kind in reference_layers:
        status_class = "arch-status"
        if kind == "target":
            status_class += " arch-target"
        elif kind == "sim":
            status_class += " arch-sim"
        st.markdown(
            f"""
            <div class="arch-layer">
              <span class="arch-meta">{heading}</span>
              <h4>{technology}</h4>
              <p>{capability}</p>
              <span class="{status_class}">{status.upper()}</span>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if heading != reference_layers[-1][0]:
            st.markdown('<div class="arch-down">↓</div>', unsafe_allow_html=True)

    st.markdown("#### Business-to-technology mapping")
    mapping_rows = [
        {
            "Business / functional capability": "Applicant onboarding and loan application",
            "Technical component / service": "Streamlit UI and Python application logic",
            "Status": "Implemented",
        },
        {
            "Business / functional capability": "Applicant data consolidation",
            "Technical component / service": "Python BigQuery client and BigQuery tables",
            "Status": "Implemented",
        },
        {
            "Business / functional capability": "Specialised loan checks",
            "Technical component / service": "Seven rule-based Python assessment components",
            "Status": "Implemented",
        },
        {
            "Business / functional capability": "External credit and registry verification",
            "Technical component / service": "Mock CIBIL and mock CERSAI services",
            "Status": "Simulated",
        },
        {
            "Business / functional capability": "Policy and document knowledge retrieval",
            "Technical component / service": "Document repository, OCR and RAG / vector search",
            "Status": "Target state – not implemented",
        },
        {
            "Business / functional capability": "Human decision and auditability",
            "Technical component / service": "Credit Officer Dashboard and BigQuery decision records",
            "Status": "Implemented",
        },
        {
            "Business / functional capability": "Agent memory, monitoring and feedback loop",
            "Technical component / service": "Session/context store, evaluation and monitoring services",
            "Status": "Target state – not implemented",
        },
    ]
    st.dataframe(mapping_rows, use_container_width=True, hide_index=True)

    st.markdown("""
    <div class="arch-note">
      <b>How to read this architecture:</b> the functional layer describes what the bank lending process needs
      to do; the technical layer identifies the application, data platform, orchestration logic and services
      that support those capabilities. The prototype implements a limited, rule-based version of this design.
      Dedicated agent memory, RAG/policy retrieval, automated document ingestion, formal agent evaluation
      and autonomous LLM agents are proposed extensions, not current features.
    </div>
    """, unsafe_allow_html=True)