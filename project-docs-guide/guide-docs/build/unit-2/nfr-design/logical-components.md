# Logical Components — Unit 2: Backend REST & AI Integrations

## Component Architecture

```mermaid
flowchart TD
    subgraph FASTAPI["FastAPI Application"]
        MW["Request Logging Middleware"]
        CORS["CORS Middleware"]
        
        subgraph ROUTES["Route Handlers"]
            R1["GET /health"]
            R2["POST /synthesis/generate"]
            R3["GET /transactions"]
            R4["GET /analytics/summary"]
            R5["GET /transactions/{id}/deepdive"]
        end
        
        subgraph SERVICES["Service Layer"]
            ORC["OrchestratorService"]
            GEM["GeminiService"]
            FB["FallbackGenerator"]
        end
        
        subgraph CONFIG["Configuration"]
            CFG["AppConfig"]
            DOT[".env loader"]
        end
    end
    
    subgraph CORE["Unit 1: Core Engine (imported)"]
        SYN["DataSynthesizer"]
        ENG["RuleEngine"]
        MDL["SQLModel Models"]
    end
    
    subgraph EXTERNAL["External"]
        GAPI>"Gemini API"]
        SQDB[("SQLite DB")]
    end
    
    MW --> ROUTES
    CORS --> MW
    ROUTES --> ORC
    R5 --> GEM
    GEM -->|"Failover"| FB
    ORC --> SYN
    ORC --> ENG
    ORC --> MDL
    GEM --> GAPI
    MDL --> SQDB
    CFG --> GEM
    DOT --> CFG
```

## Component Inventory

### Layer 1: Middleware
| Component | File | Responsibility |
|-----------|------|---------------|
| RequestLoggingMiddleware | `api/middleware.py` | Log all requests: method, path, status, duration |
| CORS Middleware | `api/main.py` | Allow all origins (open CORS) |

### Layer 2: Route Handlers
| Component | File | Endpoints |
|-----------|------|-----------|
| HealthRouter | `api/routes/health.py` | `GET /health` |
| SynthesisRouter | `api/routes/synthesis.py` | `POST /synthesis/generate` |
| TransactionsRouter | `api/routes/transactions.py` | `GET /transactions`, `GET /transactions/{id}/deepdive` |
| AnalyticsRouter | `api/routes/analytics.py` | `GET /analytics/summary` |

### Layer 3: Services
| Component | File | Responsibility |
|-----------|------|---------------|
| OrchestratorService | `api/services/orchestrator.py` | Coordinates synthesis, evaluation, and data retrieval |
| GeminiService | `api/services/gemini_service.py` | Manages Gemini API calls with 3-tier failover |
| FallbackGenerator | `api/services/fallback.py` | Generates local rule-based explanations |

### Layer 4: Configuration & Schemas
| Component | File | Responsibility |
|-----------|------|---------------|
| AppConfig | `api/config.py` | Load env vars + .env, expose typed config |
| API Schemas | `api/schemas.py` | Pydantic response models (TransactionResponse, DeepDiveResponse, etc.) |

### Layer 5: Core Integration (Unit 1 — imported, not modified)
| Component | Import Path | Used By |
|-----------|-------------|---------|
| Transaction, TransactionRuleException | `core.models` | OrchestratorService, Schemas |
| evaluate_transaction | `core.engine` | OrchestratorService |
| generate_transactions | `core.synthesizer` | OrchestratorService |
| RULE_REGISTRY | `core.rules` | FallbackGenerator |

## File Structure

```text
api/
├── __init__.py
├── main.py                  # FastAPI app, middleware, CORS, router registration
├── config.py                # AppConfig with env var loading
├── schemas.py               # Pydantic response models
├── middleware.py             # Request logging middleware
├── routes/
│   ├── __init__.py
│   ├── health.py            # GET /health
│   ├── synthesis.py         # POST /synthesis/generate
│   ├── transactions.py      # GET /transactions, GET /transactions/{id}/deepdive
│   └── analytics.py         # GET /analytics/summary
└── services/
    ├── __init__.py
    ├── orchestrator.py      # Business logic coordination
    ├── gemini_service.py    # Gemini API with failover
    └── fallback.py          # Local rule-based explanation generator
```
