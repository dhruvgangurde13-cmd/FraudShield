# User Stories

## Organization Strategy: User Journey-Based

### Journey 1: Automated Data Pipeline & Synthesis (System Integrator)
**Story 1: Synthesize Transaction Data**
As a System Integrator, I want the backend to automatically generate 1,000 synthetic transactions in INR on startup, so that the application has realistic data to evaluate without external dependencies.
- **Acceptance Criteria**:
  - *Given* the system starts up and detects no pre-existing SQLite database with data.
  - *When* the backend initializes.
  - *Then* it generates 1,000 randomized but realistic transactions with distinct rule-configurable patterns.
  - *And* persists them into the SQLite database.

**Story 2: Evaluate Transactions Against Rules Engine**
As a System Integrator, I want every persisted transaction to pass through a rules-engine, so that specific attributes (Velocity, High Value, Geolocation, Hours, Category) are tagged.
- **Acceptance Criteria**:
  - *Given* a generated transaction dataset in the SQLite DB.
  - *When* the data passes through the rule engine (upon request or startup).
  - *Then* a risk score from 0 to 100 is computed and attached.

### Journey 2: Fraud Evaluation & Triage (Compliance Investigator)
**Story 3: Dashboard Manual Refresh View**
As a Bank Compliance Investigator, I want to access a central Streamlit dashboard, so that I can see the color-coded transaction table, total statistics, top merchants flagged, and filter through high-risk alerts.
- **Acceptance Criteria**:
  - *Given* I navigate to the local Streamlit dashboard URL.
  - *When* the app loads or I hit the manual refresh button.
  - *Then* I see a grid view displaying transactions dynamically color-coded by the 0-100 assigned risk score.

**Story 4: Gemini-Powered Deep Dive Analysis**
As a Bank Compliance Investigator, I want to click on a specific flagged transaction and see an AI-generated analysis, so that I have a clear textual explanation of why it was flagged and what my recommended next step is.
- **Acceptance Criteria**:
  - *Given* I am reviewing a High-Risk transaction in the UI table.
  - *When* I click on its details/alert panel.
  - *Then* the application sends the exact transaction metadata and tripped rules to the Gemini API.
  - *And* I receive a readable natural language breakdown of the pattern analysis.
