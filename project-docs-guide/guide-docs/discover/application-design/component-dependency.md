# Component Dependencies

## Mermaid Dependency Graph

```mermaid
graph TD
    UI[Streamlit Dashboard - Port 8501]
    API[FastAPI Server - Port 8000]
    
    Synth[Data Synthesizer Service]
    Eval[Fraud Evaluation Service]
    Gemini[Gemini AI Interface]
    Rules[OOP BaseRule Implementations]
    
    SQLM[SQLModel Data Repository]
    DB[(SQLite Storage)]
    ExtAI>Google Gemini API]
    
    UI -->|JSON/HTTP GET & POST| API
    
    API -->|Route Triggers| Synth
    API -->|Route Triggers| Eval
    API -->|Route Triggers| Gemini
    
    Eval -->|Iterator Strategy| Rules
    Rules -->|Read Parameters| SQLM
    
    Synth -->|Object Instantiation| SQLM
    Eval -->|Object Tagging| SQLM
    
    Gemini -->|Format| SQLM
    Gemini -->|Internet Outbound| ExtAI
    
    SQLM -->|Direct I/O Driver| DB
```

## Dependency Descriptions & Data Flow
1. **Frontend to Backend**: Pure HTTP REST connections without WebSockets. The UI knows absolutely nothing about the database, SQLite, or Rules directly—only the exposed definitions provided by the FastAPI routers.
2. **Backend Services to Data Layer**: ALL application services funnel exclusively through `SQLModelRepository`. No service runs raw SQL string evaluations unless abstracted by the component boundary to prevent structural rot.
3. **External Systems**: The Gemini Service exists at the exact bounding edge to wrap potential 12-second HTTP timeouts or key failures gracefully into HTTP 500s or 503s handled by the parent FastAPI routers.
