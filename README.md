BankFlow AI -- Agentic AI Personal Loan Approval Demo
A Streamlit-based demonstration of an AI-assisted personal-loan assessment workflow for an Indian banking context. It brings applicant information, structured data, assessment checks and human credit-officer review into one demo workflow.
Important: This is a demonstration prototype, not a production lending system. Applicant data and external-check responses are illustrative/simulated. It does not access a bank's production systems or provide live credit-bureau/CERSAI verification. Final credit decisions require authorized human review.
Live Demo
Open the BankFlow AI Streamlit Demo
Project Overview
Personal-loan processing commonly involves identity and document checks, income verification, credit assessment, repayment-capacity analysis, risk checks and an authorized sanction decision.
BankFlow AI demonstrates a structured workflow for organizing these activities and presenting assessment information for human review. It illustrates the business process and supporting data flow; it does not replace a bank's credit policy or decision-making authority.
Key Features
Applicant information capture through a Streamlit interface.
Structured loan-assessment workflow with multiple assessment components.
Presentation of assessment outcomes and relevant observations.
Simulated external verification responses where represented in the demo.
Human credit-officer review and decision capture.
Persistence of demonstration records and officer decisions using Google BigQuery.
Git-based source-code version control and iterative UI refinement.
Technology Stack
Technology                          Purpose
Python                              Application logic
Streamlit                           Interactive web application
Google BigQuery Sandbox             Structured data storage and querying for the demo
Git                                 Source-code version control and change tracking
BigQuery Data Layer
The project uses Google BigQuery Sandbox with the bankflow_db dataset as its demonstration data layer.
The implemented data model includes core tables for:
customers
accounts
transactions
loan_applications
loans
repayments
credit_scores
kyc_documents
fraud_alerts
officer_decisions
BigQuery supports storing and querying demo records, including officer-decision information. This does not imply a connection to a bank's production database or access to real customer records.
High-Level Workflow
Applicant information: Capture applicant details and the loan request.
Assessment: Run the configured assessment components against available demo data.
Verification indicators: Display the checks represented in the prototype. External checks are simulated unless explicitly connected to an authorized live service.
Assessment summary: Present outcomes and observations to support review.
Human review: An authorized credit officer reviews the information and records the decision.
Data persistence: Store relevant demo records and officer decisions in BigQuery.
Run Locally
1. Clone the repository
Replace the placeholders with your actual GitHub repository URL and folder name.
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd <YOUR_REPOSITORY_FOLDER>
2. Create and activate a virtual environment
Windows
python -m venv .venv
.venv\\Scripts\\activate
macOS / Linux
python3 -m venv .venv
source .venv/bin/activate
3. Install dependencies
If the repository contains requirements.txt:
pip install -r requirements.txt
4. Configure BigQuery access
For the BigQuery-connected workflow:
Use a Google Cloud project where BigQuery is enabled.
Configure credentials using the authentication method supported by the application.
Ensure the account has the required BigQuery permissions.
Do not commit service-account JSON files, private keys, tokens or other credentials to GitHub.
The demo dataset used during development is bankflow_db; update project-specific configuration if using another authorized project.
5. Start the Streamlit application
If the main application file is named app.py:
streamlit run app.py
If your repository uses a different entry-point filename, replace app.py with that filename.
Repository Contents
The repository contains the application source code and related project assets. File names and folder structure may vary according to the final repository version.
Responsible Use and Limitations
This is an educational/demo prototype, not a production loan-origination or credit-decision system.
Use synthetic or otherwise authorized test data only.
CIBIL and CERSAI-related checks shown in the demo are simulated unless a permitted live integration is explicitly implemented.
BigQuery is used as the demo data layer; it is not connected to a bank's production systems.
Assessment outputs are decision-support information. Final lending decisions must follow the lender's policies and applicable regulations and remain with an authorized human decision-maker.
Do not use this prototype to make real lending, eligibility or financial decisions.
Development and Version Control
Git was used to track project changes during development, including iterative UI and code refinements. The revision history supported organized updates and the redeployment of the Streamlit application.
Author
Sheikh Faheem Ahmed
LinkedIn: Sheikh Faheem Ahmed
Portfolio: Portfolio Website
BankFlow AI -- Agentic AI Personal Loan Approval Demo