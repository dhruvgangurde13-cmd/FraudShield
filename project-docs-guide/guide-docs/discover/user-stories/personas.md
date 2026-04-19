# User Personas

## Persona 1: Bank Compliance / Fraud Investigator (Primary)
- **Role**: Senior Fraud Analyst / Compliance Officer
- **Goals**: 
  - Quickly identify and halt highly suspicious transactions.
  - Understand *why* a transaction was flagged without having to manually correlate five different engine rules.
  - View overall fraud trends and statistics across the aggregated 1,000 synthetic transaction set.
- **Pain Points**: 
  - Overwhelmed by too many false positive alerts from basic rules.
  - Needs actionable intelligence, not just a score.
  - Lacks technical skills to interact directly with the backend API or SQL.
- **Interaction with System**: Exclusive interaction through the interactive Streamlit dashboard.

## Persona 2: Backend/System Integrator (Secondary)
- **Role**: IT Backend Developer
- **Goals**: 
  - Validate that the REST API correctly evaluates scoring logic and persists it to SQLite.
  - Check system health and trigger new synthetic generation payloads via HTTP points.
- **Pain Points**: 
  - Hard to verify rule integrations when system dependencies are too heavy.
- **Interaction with System**: Direct endpoint consuming through FastAPI REST points.
