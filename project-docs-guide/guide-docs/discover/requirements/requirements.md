# FraudShield Requirements Document

## Intent Analysis Summary
- **User Request**: Build "FraudShield" — an AI-powered fraud detection dashboard for banking transactions complying with RBI mandates.
- **Request Type**: New Project
- **Scope Estimate**: System-wide (Core logic, REST API, Streamlit Dashboard)
- **Complexity Estimate**: Moderate

## Functional Requirements
1. **Synthetic Data Generation**: Generate 1,000 synthetic transaction records in ₹, containing both normal and suspicious patterns.
2. **Rule-Based Engine**: Evaluate transactions against configurable rules:
   - High value transactions (above ₹50,000 threshold)
   - Unusual transaction hours (midnight - 5AM)
   - Rapid successive transactions (velocity check)
   - Geographic anomaly (transaction from new city)
   - Merchant category mismatch
3. **Risk Scoring**: Combine rule signals to assign a single risk score between 0-100.
4. **AI Analysis**: Use Gemini API to analyze explicitly flagged transactions for deeper pattern explanations and recommendations.
5. **Data Persistence**: Store transactions in a SQLite database with a proper schema. Generate data once, and rely on existing data if the database exists.
6. **Analytics**: Calculate fraud rate trends, category breakdowns, risk distributions, and identify top flagged merchants.
7. **REST API**: A FastAPI backend providing access to the core logic.
8. **Dashboard UI**: A Streamlit dashboard interface providing:
   - Transaction table with color-coded risk levels
   - Risk charts and transaction filters
   - Alert detail panel for specific transaction inspection
   - Manual refresh button to manually reload/load flagged transactions

## Non-Functional Requirements
1. **Context & Currency**: Strictly use Indian banking and merchant configurations; monetary currency exclusively in ₹ (INR).
2. **Resource Optimization**: Designed to operate reliably on a Windows host structure with constraints up to 4GB RAM.
3. **Dependencies**: Ensure minimal footprint with carefully justified package additions.
4. **Testing**: Develop using a strict Test-Driven Development (TDD) approach across the entire application using `pytest`, maintaining at least 90% code coverage.

## Key Requirements Summary
FraudShield merges traditional banking rule engines directly with a Gemini-driven AI layer to audit transactions accurately for enterprise-use cases. Engineered as a fast API back-end, analysis is visualized in a resource-efficient Streamlit dash application designed for local minimal-resource setups.
