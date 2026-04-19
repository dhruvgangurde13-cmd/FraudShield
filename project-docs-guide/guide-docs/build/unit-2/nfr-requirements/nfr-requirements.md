# NFR Requirements — Unit 2: Backend REST & AI Integrations

## Performance Requirements

### NFR-PERF-001: Transaction Endpoint Response Time
- **Target**: `GET /transactions` must respond within **< 500ms** including filtering, query execution, and JSON serialization
- **Scope**: All 1,000 records with optional filters applied
- **Measurement**: From request received to response sent (server-side)
- **Rationale**: Dashboard needs fast refresh for real-time feel

### NFR-PERF-002: Analytics Endpoint Response Time
- **Target**: `GET /analytics/summary` must respond within **< 500ms**
- **Scope**: All on-the-fly aggregations computed from SQLite
- **Rationale**: Analytics panel should load instantly alongside transaction table

### NFR-PERF-003: Synthesis Endpoint Response Time
- **Target**: `POST /synthesis/generate` must complete within **< 5 seconds**
- **Scope**: Clear DB + generate 1,000 records + evaluate all + persist
- **Rationale**: This is a batch operation; user expects a brief wait but not excessive

### NFR-PERF-004: Deep-Dive Endpoint Response Time
- **Target**: `GET /transactions/{id}/deepdive` must respond within **< 12 seconds** maximum
- **Primary path**: Gemini API call with 12-second timeout
- **Fallback path**: Local rule-based explanation in < 100ms
- **Rationale**: AI analysis is inherently slower; 12s is acceptable for detailed analysis

### NFR-PERF-005: Memory Footprint
- **Target**: FastAPI server process must stay within **< 200MB** RAM
- **Constraint**: Total system must fit within 4GB RAM (shared with OS, Python, SQLite, Streamlit)
- **Allocation**: ~200MB FastAPI + ~200MB Streamlit + ~100MB SQLite + OS overhead

---

## Reliability & Availability Requirements

### NFR-REL-001: Graceful Degradation (Gemini Failover)
- Primary model failure → automatic fallback to secondary model
- Secondary model failure → automatic fallback to local rule-based explanation
- **No endpoint should ever return 5xx due to Gemini unavailability**
- Deep-dive always returns a result (AI or fallback), never fails

### NFR-REL-002: Database Resilience
- SQLite auto-creation on first startup if database file missing
- Atomic transactions for synthesis pipeline (rollback on failure)
- No data corruption on unexpected shutdown (SQLite WAL mode recommended)

### NFR-REL-003: Startup Resilience
- Server must start even if Gemini API key is missing
- Missing API key = deep-dive endpoints use local fallback only
- Clear log warning on startup if API key is not configured

---

## Security Requirements

### NFR-SEC-001: API Key Protection
- Gemini API key loaded from environment variable or .env file
- API key MUST NOT appear in: logs, error responses, API responses, stack traces
- .env file must be in .gitignore

### NFR-SEC-002: Input Validation
- All query parameters validated via FastAPI/Pydantic automatic validation
- Transaction ID validated as positive integer
- Filter values sanitized (risk_level must be in allowed enum)
- Invalid inputs return 422 with descriptive error (FastAPI default)

### NFR-SEC-003: CORS Policy
- **Open CORS** — allow all origins (`*`)
- Rationale: Local-only deployment, no public internet exposure
- CORS middleware applied at application level

### NFR-SEC-004: SQL Injection Prevention
- All database queries via SQLModel/SQLAlchemy ORM (no raw SQL)
- Parameterized queries inherent in ORM usage

---

## Concurrency & Scalability Requirements

### NFR-CONC-001: Async Single Worker Model
- FastAPI runs on single uvicorn worker with async/await
- I/O-bound operations (Gemini API calls, SQLite queries) use async
- No multi-process workers (conserves RAM on 4GB machine)
- Async allows concurrent handling of multiple dashboard requests

### NFR-CONC-002: Gemini Call Isolation
- Each deep-dive request manages its own Gemini session
- No shared state between concurrent Gemini calls
- Timeout applies per-request (12 seconds per call)

---

## Logging & Observability Requirements

### NFR-LOG-001: Standard Request Logging
- Log all incoming requests: method, path, status code, response time (ms)
- Format: structured log lines with timestamp
- Output: stdout (console) for development

### NFR-LOG-002: Error Logging
- Log all errors with full stack traces
- Include request context (path, parameters) in error logs
- Log Gemini API failures with error type (timeout, auth, parse)

### NFR-LOG-003: Audit Events
- Log synthesis trigger events (who/when/count)
- Log deep-dive requests (transaction ID, model used, source)
- Log failover events (primary → fallback → local)

### NFR-LOG-004: Sensitive Data Exclusion
- Never log API keys, full request/response bodies to Gemini
- Log Gemini model used and response time, not content

---

## Maintainability & Testing Requirements

### NFR-TEST-001: Test Coverage Target
- **Target**: ≥ 90% code coverage for Unit 2 (`api/` package)
- Coverage measured by `pytest-cov`
- Coverage includes route handlers, orchestration, Gemini service, fallback

### NFR-TEST-002: Gemini API Mocking Strategy
- **All Gemini calls mocked** in unit tests (no real API calls)
- Use `unittest.mock.patch` or `pytest-mock` for Gemini client
- Mock scenarios: successful response, timeout, parse error, auth failure
- Zero test dependency on external network or API keys

### NFR-TEST-003: API Endpoint Testing
- Use FastAPI `TestClient` (httpx-based) for endpoint tests
- Test all endpoints with valid and invalid inputs
- Test filter combinations for transaction listing
- Test deep-dive failover chain (primary → fallback → local)

### NFR-TEST-004: Database Testing
- Use in-memory SQLite (`sqlite:///:memory:`) for all tests
- No persistent test databases
- Each test gets a fresh database session (fixture isolation)
