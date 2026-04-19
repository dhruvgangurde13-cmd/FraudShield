# Services & Orchestration

## Mermaid Sequence Diagram

```mermaid
sequenceDiagram
    participant UI as Streamlit Dashboard
    participant API as FastAPI Router
    participant Svc as Base Orchestrator
    participant Synthesizer as DataSynthesizer
    participant RE as RuleEngine
    participant DB as SQLModelRepository
    participant AI as Gemini Service

    UI->>API: POST /synthesis/generate
    API->>Svc: init_generation()
    Svc->>DB: clear_existing()
    Svc->>Synthesizer: generate_transactions(1000)
    Synthesizer-->>Svc: List[TransactionModel]
    Svc->>DB: bulk_insert()
    Svc-->>API: Success Status
    API-->>UI: Reload Signal OK

    UI->>API: GET /transactions
    API->>Svc: fetch_and_evaluate_all()
    Svc->>DB: fetch_transactions()
    DB-->>Svc: Raw Transactions
    
    loop Over 1000 Transactions
        Svc->>RE: evaluate_transaction(Tx)
        RE-->>Svc: Assessed Payload (Score, Rule Tags)
    end

    Svc-->>API: Evaluated Array Mapping
    API-->>UI: Color-coded Table JSON

    UI->>API: GET /transactions/{id}/deepdive
    API->>Svc: request_investigation(id)
    Svc->>DB: fetch_transaction(id)
    Svc->>AI: request_deep_dive(Tx Context)
    AI-->>Svc: Resolution/Explanation Markdown
    Svc-->>API: Response
    API-->>UI: Formatted Panel
```

## Service Details

### Data Initiation Service (Orchestrator Subset)
This service manages ensuring data flows logically downwards. When the application first boots without a DB, the system auto-registers the structure and calls the Synthesizer service. It is distinct and highly isolated strictly protecting database race states.

### Evaluation Service (Orchestrator Subset)
This service connects strictly memory outputs of RuleEngine against static raw models surfaced from the DB layer. Operations should be computationally pure since database modifications will NOT occur directly during an Evaluation sweep to maximize API speed throughput against the dashboard interface.
