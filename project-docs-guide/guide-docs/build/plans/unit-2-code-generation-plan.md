# Code Generation Plan — Unit 2: Backend REST & AI Integrations

## Unit Context

- **Unit**: Unit 2 — Backend REST & AI Integrations
- **Stories**: Story 4 (Gemini Deep Dive), Interface Glue (HTTP surfaces for queries + LLM proxy)
- **Dependencies**: Unit 1 (Core Engine) — imports `Transaction`, `TransactionRuleException`, `evaluate_transaction`, `generate_transactions`, `RULE_REGISTRY`
- **Project Type**: Greenfield monolith — code at workspace root under `api/` package

## Target File Structure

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
    ├── gemini_service.py    # Gemini API with 3-tier failover
    └── fallback.py          # Local rule-based explanation generator

tests/api/
├── __init__.py
├── conftest.py              # FastAPI TestClient + DB fixtures
├── test_health.py
├── test_synthesis.py
├── test_transactions.py
├── test_analytics.py
├── test_deepdive.py
├── test_gemini_service.py
└── test_fallback.py
```

---

## Plan Steps

- [x] **Step 1**: Update `requirements.txt` with Unit 2 dependencies (fastapi, python-dotenv, google-genai, httpx)
- [x] **Step 2**: Create `api/__init__.py` and `api/config.py` — AppConfig with env var + .env loading
- [x] **Step 3**: Create `api/schemas.py` — All Pydantic response models (TransactionResponse, RuleExceptionResponse, GenerationResponse, AnalyticsSummaryResponse, RiskDistribution, MerchantFlag, DeepDiveResponse, ErrorResponse)
- [x] **Step 4**: Create `api/services/fallback.py` — Local rule-based fallback explanation generator using RULE_REGISTRY templates
- [x] **Step 5**: Create `api/services/gemini_service.py` — GeminiService with 3-tier failover (primary → fallback → local), prompt building, response parsing, 12s timeout
- [x] **Step 6**: Create `api/services/orchestrator.py` — OrchestratorService coordinating synthesis pipeline, transaction retrieval with filtering, analytics aggregation, deep-dive investigation
- [x] **Step 7**: Create `api/middleware.py` — Request logging middleware (single-line format)
- [x] **Step 8**: Create `api/routes/health.py` — GET /health endpoint
- [x] **Step 9**: Create `api/routes/synthesis.py` — POST /synthesis/generate endpoint
- [x] **Step 10**: Create `api/routes/transactions.py` — GET /transactions (with filters) + GET /transactions/{id}/deepdive
- [x] **Step 11**: Create `api/routes/analytics.py` — GET /analytics/summary endpoint
- [x] **Step 12**: Create `api/main.py` — FastAPI app assembly (CORS, middleware, router registration, DB init on startup)
- [x] **Step 13**: Create `.env.example` — Template for environment variables
- [x] **Step 14**: Create test fixtures — `tests/api/__init__.py` and `tests/api/conftest.py` (TestClient, in-memory SQLite, mock Gemini)
- [x] **Step 15**: Create `tests/api/test_health.py` — Health endpoint tests
- [x] **Step 16**: Create `tests/api/test_synthesis.py` — Synthesis endpoint tests (generate, verify count, atomic rollback)
- [x] **Step 17**: Create `tests/api/test_transactions.py` — Transaction listing + filter tests
- [x] **Step 18**: Create `tests/api/test_analytics.py` — Analytics aggregation tests
- [x] **Step 19**: Create `tests/api/test_deepdive.py` — Deep-dive endpoint tests (primary success, failover chain, 404)
- [x] **Step 20**: Create `tests/api/test_gemini_service.py` — GeminiService unit tests (all mocked: success, timeout, parse error)
- [x] **Step 21**: Create `tests/api/test_fallback.py` — FallbackGenerator unit tests (all 5 rule templates)
- [x] **Step 22**: Create `guide-docs/build/unit-2/code/code-generation-summary.md` — Documentation summary of generated code

---

## Story Traceability

| Story | Steps Implementing |
|-------|-------------------|
| Interface Glue (HTTP surfaces) | Steps 1-3, 6-12, 14-18 |
| Story 4 (Gemini Deep Dive) | Steps 4-5, 10, 19-21 |
| Cross-cutting (config, logging, tests) | Steps 1-2, 7, 13-14, 22 |

## Dependencies

- **Unit 1 imports used**: `core.models.Transaction`, `core.models.TransactionRuleException`, `core.engine.evaluate_transaction`, `core.synthesizer.generate_transactions`, `core.rules.RULE_REGISTRY`
- **External**: Google Gemini API (mocked in tests)
- **Database**: SQLite via SQLModel (same DB as Unit 1)

## Key Design Decisions

- Async route handlers for Gemini calls; sync DB operations via `run_in_executor` if needed
- All Gemini calls mocked in tests — zero network dependency
- In-memory SQLite for test isolation
- Open CORS (all origins)
- Swagger UI at `/docs` (FastAPI default, always enabled)
