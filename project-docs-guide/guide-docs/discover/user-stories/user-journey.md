# User Journey Mapping

## Mermaid Diagram

```mermaid
journey
    title FraudShield Transaction Lifecycle
    section Data Synthesis (Backend)
      REST API initializes / starts setup: 5: System Integrator
      Generates 1,000 transactions: 4: System Integrator
      Persists data to SQLite Database: 5: System Integrator
    section Fraud Evaluation (Rules Engine)
      Evaluates 5 main rule configurations: 5: System Integrator
      Calculates Risk Score (0-100): 4: System Integrator
    section Dashboard Investigation (Frontend)
      Loads the Streamlit Dashboard: 5: Compliance Investigator
      Views color-coded analytics & metrics: 4: Compliance Investigator
      Selects High-Risk transaction for review: 4: Compliance Investigator
      Gemini AI provides Deep-dive pattern analysis: 5: Gemini API
```

## Text Alternative
Phase 1: Data Synthesis (Backend)
- REST API initializes / starts setup
- Generates 1,000 transactions
- Persists data to SQLite Database

Phase 2: Fraud Evaluation (Rules Engine)
- Evaluates 5 main rule configurations
- Calculates Risk Score (0-100)

Phase 3: Dashboard Investigation (Frontend)
- Loads the Streamlit Dashboard
- Views color-coded analytics & metrics
- Selects High-Risk transaction for review
- Gemini AI provides Deep-dive pattern analysis
