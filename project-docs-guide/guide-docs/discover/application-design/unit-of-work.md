# Units of Work

## Code Organization Strategy
**Structure Strategy**: Monorepo Flat Structure
**Details**: A single Python environment using a flattened workspace hierarchy containing distinct sub-packages for isolated testing logic bounding but easy internal importing.

Proposed Workspace:
```text
FraudShield/
├── core/         # (Unit 1) SQLModel schemas, OOP Rule Engine & Data Synthesis
├── api/          # (Unit 2) FastAPI endpoints and Gemini Service integrations
├── dashboard/    # (Unit 3) Streamlit visualization frontend GUI
├── tests/        # Unified top level Pytest test suite targeting 90% metrics
└── requirements.txt
```

## Unit Definitions

### Unit 1: Core Engine & Data Synthesis
- **Responsibilities**: Map transaction schemas into strict SQLite columns. Procedurally insert exactly 1,000 synthetic records mimicking realistic and fraudulent scenarios. Calculate scoring arrays spanning 0-100 via object-oriented iterations.
- **Components Included**: SQLModel Data Repository, Data Synthesizer Utility, OOP Rule Engine.

### Unit 2: Backend REST & AI Integrations 
- **Responsibilities**: Execute standard CRUD and aggregation interfaces parsing SQL outputs to JSON bounds. Route distinct deep-dive prompts to External Gemini LLMs securely handling external network failures.
- **Components Included**: FastAPI Interface, Gemini AI Service.

### Unit 3: Dashboard Frontend
- **Responsibilities**: Build data views displaying colored data metrics cleanly. Manage presentation filtering and active manual refresh buttons.
- **Components Included**: Streamlit Dashboard UI.
