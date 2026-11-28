
# BankFlow AI
### Agentic AI-Powered Personal Loan Assessment Platform

An intelligent, multi-agent loan assessment prototype designed to demonstrate how AI-assisted workflows can streamline personal loan evaluation through coordinated verification, financial assessment, risk identification, and human-in-the-loop decision-making.

<p align="center">

**Automated Assessment | Financial Risk Analysis | Explainable Recommendations | Human Oversight**

</p>

---

# BankFlow AI
### Agentic AI-Powered Personal Loan Assessment Platform

<p align="center">

[**🚀 Live Demo**](https://bankflowai-btzkp6mkkoaqxjps358qf7.streamlit.app/) | [**💻 GitHub Repository**](https://github.com/sheikh-faheem/BankFlowAI)

</p>

## 1. Project Overview

BankFlow AI is an Agentic AI-inspired personal loan assessment platform developed to demonstrate how coordinated assessment components can support financial institutions in evaluating personal loan applications.

Traditional loan processing involves multiple activities, including applicant information validation, KYC verification, credit assessment, income verification, bank statement analysis, repayment capacity evaluation, and fraud risk identification.

These activities often involve multiple teams and systems, resulting in fragmented workflows, repetitive manual checks, and delays in decision-making.

BankFlow AI addresses these challenges through a centralized assessment platform that coordinates specialized assessment components, consolidates their outputs, identifies potential risk indicators, and presents an explainable loan assessment for credit officer review.

The solution demonstrates how an organized, modular assessment workflow can improve operational efficiency, transparency, and consistency.

> **Note:** BankFlow AI is a demonstration prototype. It uses synthetic applicant data, predefined assessment logic, and simulated external verification responses. It does not connect to live banking, credit bureau, or government verification systems.

---

## 2. Business Problem

Personal loan approval requires financial institutions to evaluate several aspects of an applicant's financial profile before making a lending decision.

Common operational challenges include:

- **Fragmented verification:** Applicant information and verification results may be distributed across different systems and workflows.
- **Manual document assessment:** Reviewing salary slips, bank statements, and supporting documents requires considerable effort.
- **Income verification challenges:** Declared income may need to be compared against actual salary credits and banking transactions.
- **Credit risk assessment:** Existing obligations and repayment capacity must be evaluated before determining loan eligibility.
- **Fraud detection:** Inconsistencies in applicant information and suspicious financial activity require additional investigation.
- **Limited transparency:** Credit officers need clear explanations of assessment outcomes and identified risks.
- **Operational delays:** Repeated checks and coordination between departments can increase processing time.

BankFlow AI demonstrates how a coordinated assessment workflow can address these challenges by organizing verification activities and consolidating their results.

---

## 3. Proposed Solution

BankFlow AI provides a centralized platform for assessing personal loan applications through coordinated assessment components.

The system brings together applicant information, financial data, verification results, predefined business rules, and risk indicators to generate a consolidated assessment.

### Key objectives

1. Organize applicant and loan application information.
2. Coordinate multiple specialized assessment components.
3. Evaluate identity and KYC-related information.
4. Verify income using financial information and supporting documents.
5. Analyze bank statements and cash flow patterns.
6. Assess credit profile and repayment capacity.
7. Identify potential fraud indicators and financial inconsistencies.
8. Consolidate assessment outcomes into a structured report.
9. Present an explainable recommendation for credit officer review.

The final lending decision remains with the authorized human credit officer.

---

## 4. Key Features

### 4.1 Applicant and Loan Assessment

- Centralized applicant information.
- Structured loan application review.
- Evaluation of relevant eligibility parameters.
- Consolidated application assessment.

### 4.2 Coordinated Assessment Components

The platform uses specialized components to demonstrate different stages of personal loan assessment.

These include:

- KYC assessment.
- PAN validation.
- Credit profile assessment.
- Credit risk evaluation.
- Salary and income verification.
- Salary slip analysis.
- Bank statement assessment.
- Cash flow analysis.
- Repayment capacity assessment.
- Fraud risk assessment.
- CERSAI-related verification simulation.

### 4.3 Income and Financial Assessment

- Review of declared applicant income.
- Salary slip assessment.
- Salary credit verification.
- Analysis of banking transactions.
- Assessment of existing financial obligations.
- Repayment capacity evaluation.

### 4.4 Credit and Risk Assessment

- Credit profile assessment.
- Credit-related risk evaluation.
- Identification of financial inconsistencies.
- Detection of potential risk indicators.
- Consolidation of assessment results.

### 4.5 Fraud and Verification Checks

- KYC-related validation.
- PAN validation demonstration.
- Fraud indicator assessment.
- Simulated external verification responses.
- Identification of potential application inconsistencies.

### 4.6 Consolidated Decision Support

- Combined assessment results.
- Visibility into individual assessment outcomes.
- Identification of flagged parameters.
- Structured risk summary.
- Explainable recommendation.
- Human credit officer review.

---

## 5. Loan Assessment Workflow

BankFlow AI demonstrates a coordinated assessment workflow in which multiple specialized components evaluate different aspects of a loan application.

```text
                LOAN APPLICATION
                       |
                       v
             APPLICANT INFORMATION
                       |
                       v
             APPLICATION VALIDATION
                       |
                       v
              ASSESSMENT WORKFLOW
                       |
       +---------------+---------------+
       |               |               |
       v               v               v
   KYC AND PAN      CREDIT PROFILE    INCOME
   ASSESSMENT       ASSESSMENT        ASSESSMENT
       |               |               |
       v               v               v
   IDENTITY         CREDIT RISK      SALARY SLIP
   VALIDATION       EVALUATION       VERIFICATION
       |               |               |
       +---------------+---------------+
                       |
                       v
              BANK STATEMENT ANALYSIS
                       |
                       v
                CASH FLOW ANALYSIS
                       |
                       v
              REPAYMENT ASSESSMENT
                       |
                       v
               FRAUD RISK ANALYSIS
                       |
                       v
             EXTERNAL CHECK SIMULATION
                       |
                       v
             CONSOLIDATED ASSESSMENT
                       |
                       v
               CREDIT OFFICER REVIEW
                       |
                +------+------+
                |             |
                v             v
             APPROVE        REJECT
                |             |
                +------+------+
                       |
                       v
                 FINAL OUTCOME
```

The workflow is designed to demonstrate coordinated assessment and decision support. Automated assessment results do not independently authorize or disburse loans.

---

## 6. System Architecture

BankFlow AI follows a modular architecture that separates the presentation layer, assessment components, application services, utilities, and data layer.

### Architecture Components

**1. Presentation Layer**

Responsible for displaying the application interface and assessment results.

- Streamlit-based interface.
- Dashboard components.
- Applicant assessment views.
- Assessment summaries.

**2. Agent and Assessment Layer**

Responsible for executing specialized assessment activities.

- Applicant verification.
- Credit profile evaluation.
- Income and salary assessment.
- Bank statement analysis.
- Cash flow evaluation.
- Repayment assessment.
- Fraud risk identification.

**3. Services Layer**

Coordinates application-level processing and supporting operations.

- Assessment service functions.
- Verification-related processing.
- Data processing operations.
- Workflow support.

**4. Data Layer**

Manages the synthetic information used in the demonstration.

- Applicant information.
- Loan application records.
- Financial and transaction data.
- Supporting assessment data.
- BigQuery-based data demonstration.

**5. Utilities Layer**

Provides reusable functions and supporting logic.

- Data processing.
- Calculations.
- Validation.
- Shared application utilities.

**6. Human Review Layer**

Presents the consolidated assessment for review by the authorized credit officer, who retains final decision authority.

---

## 7. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application and assessment logic |
| Streamlit | Interactive web application interface |
| Google BigQuery | Data storage and querying demonstration |
| SQL | Structured data querying |
| Modular assessment components | Specialized loan evaluation activities |
| Rule-Based Evaluation | Predefined eligibility and risk assessment |
| Git | Version control |
| GitHub | Source code management and repository hosting |

---

## 8. Data and Assessment Approach

The demonstration uses synthetic applicant and financial information to represent personal loan applications.

The assessment process evaluates relevant applicant and financial attributes using predefined logic and specialized assessment components.

### Assessment dimensions

- Applicant eligibility.
- Identity and KYC-related information.
- Credit profile.
- Declared income.
- Salary slip information.
- Bank statement transactions.
- Cash flow patterns.
- Existing financial obligations.
- Repayment capacity.
- Fraud indicators.
- Verification outcomes.

The individual assessment results are consolidated to provide a structured view of the application.

The rules and thresholds used in the prototype are demonstration logic and should not be interpreted as actual bank underwriting policies or universal lending criteria.

---

## 9. Human-in-the-Loop Decision Making

BankFlow AI follows a human-in-the-loop approach.

Automated assessment components help organize applicant information, perform predefined checks, identify potential concerns, and consolidate assessment outcomes.

However, automated recommendations are not treated as a replacement for responsible lending decisions.

The authorized credit officer remains responsible for reviewing the assessment and making the final approval or rejection decision.

This approach supports:

- Human accountability.
- Explainable assessment outcomes.
- Review of flagged applications.
- Oversight of automated recommendations.
- Responsible use of AI in financial workflows.

---

## 10. Repository Structure

The project is organized into modular directories and supporting scripts.

```text
BankFlowAI/
│
├── .streamlit/
│
├── agents/
│
├── dashboard/
│
├── data/
│
├── services/
│
├── utils/
│
├── .gitignore
│
├── requirements.txt
│
├── add_arjun_credit_profile.py
├── create_customer_demo_view.py
├── generate_accounts.py
├── generate_credit_scores.py
├── generate_data.py
├── generate_fraud_alerts.py
├── generate_kyc_documents.py
├── generate_loan_applications.py
├── generate_loans.py
├── generate_repayments.py
├── generate_transactions.py
├── update_customer_income.py
│
├── test_bank_statement.py
├── test_bank_statement_agent.py
├── test_cash_flow.py
├── test_cersai_service.py
├── test_connection.py
├── test_credit_profile.py
├── test_credit_risk.py
├── test_document_processor.py
├── test_fraud_agent.py
├── test_kyc_agent.py
├── test_loan_orchestrator.py
├── test_pan_validation.py
├── test_repayment_agent.py
├── test_salary_agent.py
├── test_salary_slip.py
├── test_salary_validation.py
│
├── requirements.txt
└── README.md
```

### Directory Description

| Directory / File | Description |
|---|---|
| `.streamlit/` | Streamlit application configuration |
| `agents/` | Specialized loan assessment components |
| `dashboard/` | Application dashboard and user interface |
| `data/` | Data-related resources used by the application |
| `services/` | Supporting application and processing services |
| `utils/` | Reusable helper functions and utilities |
| `generate_*.py` | Scripts for generating synthetic banking and applicant data |
| `test_*.py` | Test scripts for assessment components and supporting services |
| `requirements.txt` | Python dependencies |
| `.gitignore` | Files and folders excluded from version control |

*The repository structure above reflects the project files and folders currently listed in the GitHub repository.*

---

## 11. Installation and Setup

Follow these steps to run BankFlow AI locally.

### Prerequisites

Ensure the following are installed:

- Python 3.10 or later, subject to dependency compatibility.
- pip.
- Git.

### Step 1: Clone the Repository

```bash
git clone https://github.com/sheikh-faheem/BankFlowAI.git
```

Navigate into the project directory:

```bash
cd BankFlowAI
```

### Step 2: Create a Virtual Environment

Create an isolated Python environment:

```bash
python -m venv venv
```

Activate the environment.

**Windows:**

```bash
venv\Scripts\activate
```

**macOS / Linux:**

```bash
source venv/bin/activate
```

### Step 3: Install Dependencies

Install the required Python packages:

```bash
pip install -r requirements.txt
```

### Step 4: Run the Application

Launch the Streamlit application using its main entry-point file:

```bash
streamlit run <path-to-main-streamlit-file.py>
```

Replace the placeholder with the actual Streamlit entry-point file located in the `dashboard/` directory.

Once the application starts, Streamlit will display a local URL in the terminal.

Open the displayed URL in your browser. The default local address is:

```text
http://localhost:8501
```

### Step 5: Explore the Demo

After launching the application:

1. Open the BankFlow AI dashboard.
2. Explore the available applicant and loan assessment interface.
3. Select or review the available sample applicant data.
4. Initiate or explore the assessment workflow.
5. Review the individual assessment results.
6. Examine the identified risk indicators and verification outcomes.
7. Review the consolidated assessment summary.
8. Examine the recommendation presented for credit officer review.

**Note:** The application uses synthetic demonstration data and simulated verification responses. The exact navigation and available actions depend on the implemented application version.

---

## 12. Data Generation and Testing

The repository includes supporting Python scripts for generating synthetic banking and applicant information.

### Data Generation Scripts

| Script | Purpose |
|---|---|
| `generate_data.py` | Generates demonstration data |
| `generate_accounts.py` | Generates account-related data |
| `generate_credit_scores.py` | Generates credit score data |
| `generate_fraud_alerts.py` | Generates fraud alert data |
| `generate_kyc_documents.py` | Generates KYC-related demonstration data |
| `generate_loan_applications.py` | Generates loan application records |
| `generate_loans.py` | Generates loan-related data |
| `generate_repayments.py` | Generates repayment records |
| `generate_transactions.py` | Generates transaction records |
| `add_arjun_credit_profile.py` | Adds a demonstration credit profile |
| `create_customer_demo_view.py` | Creates a customer demonstration view |
| `update_customer_income.py` | Updates demonstration customer income information |

These scripts support the creation and modification of synthetic data used in the prototype.

### Test Scripts

The repository also contains test scripts covering different assessment components and supporting services.

Examples include:

- Bank statement assessment.
- Cash flow analysis.
- CERSAI service simulation.
- Credit profile assessment.
- Credit risk evaluation.
- Document processing.
- Fraud assessment.
- KYC assessment.
- Loan orchestration.
- PAN validation.
- Repayment assessment.
- Salary assessment.
- Salary slip processing.
- Salary validation.

Individual test scripts can be executed using:

```bash
python test_file_name.py
```

Replace `test_file_name.py` with the specific test script you want to execute.

---

## 13. Security and Data Considerations

BankFlow AI is designed for demonstration and evaluation purposes.

- Synthetic applicant data is used.
- No real customer banking information should be uploaded.
- External verification responses are simulated.
- Credentials and sensitive configuration must be stored securely.
- Production deployment would require appropriate authentication and authorization controls.
- Sensitive financial information would require encryption and access controls.
- Audit logging and regulatory compliance would need to be implemented and validated before production use.

---

## 14. Current Scope and Limitations

BankFlow AI is a proof-of-concept application and is not a production-grade lending platform.

| Area | Demonstration Scope |
|---|---|
| Applicant information | Synthetic data |
| Loan assessment | Coordinated assessment workflow |
| Eligibility evaluation | Predefined assessment logic |
| Income verification | Demonstration assessment |
| Bank statement analysis | Demonstration assessment |
| Credit bureau | Simulated verification |
| CERSAI | Simulated verification |
| Fraud assessment | Demonstration risk evaluation |
| Data layer | BigQuery-based demonstration |
| Decision support | Consolidated assessment and recommendation |
| Final approval | Human credit officer |
| Loan disbursement | Not implemented as a live banking operation |

### Future Enhancements

Potential future improvements include:

- Integration with authorized credit bureau APIs.
- Secure KYC and document verification integrations.
- Production-grade data pipelines.
- Advanced fraud detection models.
- Explainable machine learning-based credit risk assessment.
- Role-based access control for banking teams.
- Comprehensive audit trails.
- Model monitoring and performance evaluation.
- Integration with loan origination and servicing systems.
- Secure deployment within an enterprise cloud environment.

These are proposed enhancements, not claims about currently implemented features.

---

## 15. Business Value

BankFlow AI demonstrates how a coordinated assessment workflow can support personal loan processing.

### Operational Efficiency

- Organizes multiple assessment activities within a centralized workflow.
- Reduces repetitive manual coordination in the demonstrated process.
- Supports structured evaluation of applicant information.

### Improved Transparency

- Presents individual assessment outcomes.
- Makes potential exceptions and risk indicators easier to review.
- Provides a consolidated view of the application.

### Consistent Evaluation

- Applies predefined assessment logic.
- Organizes multiple financial and verification checks.
- Supports a structured approach to application evaluation.

### Better Decision Support

- Consolidates relevant applicant information.
- Highlights potential risks and inconsistencies.
- Helps credit officers review applications systematically.

### Responsible AI Adoption

- Retains human oversight.
- Distinguishes automated assessment from final lending authority.
- Demonstrates a controlled approach to AI-assisted financial workflows.

---

## 16. Disclaimer

BankFlow AI is an educational and demonstration prototype developed to showcase an AI-assisted personal loan assessment workflow.

It does not represent the actual underwriting process, internal policies, credit scoring models, or approval mechanisms of any specific bank or financial institution.

All sample applicant data and simulated verification responses are intended solely for demonstration.

The application must not be used to make actual lending decisions or process real customer loan applications.

---

## 17. Author

**Developed as part of a Business Analyst – Data & AI Presales assignment.**

**Project:** BankFlow AI – Agentic AI Personal Loan Approval Demo

**GitHub Repository:**  
https://github.com/sheikh-faheem/BankFlowAI

---

<p align="center">

**BankFlow AI**

*Bringing intelligent assessment, coordinated workflows, and human decision-making together.*

</p>
