# NFR Design Patterns — Unit 2: Backend REST & AI Integrations

## Pattern 1: Gemini 3-Tier Failover (Resilience)

```mermaid
flowchart TD
    REQ["Deep-Dive Request"] --> P["Try Primary: gemini-3.1-pro"]
    P -->|"Success (< 12s)"| R1["Return AI response\nmodel: primary"]
    P -->|"Timeout / Error"| LOG1["LOG: primary_failover"]
    LOG1 --> F["Try Fallback: gemini-2.5-flash"]
    F -->|"Success (< 12s)"| R2["Return AI response\nmodel: fallback"]
    F -->|"Timeout / Error"| LOG2["LOG: fallback_failover"]
    LOG2 --> L["Generate Local Explanation"]
    L --> R3["Return rule-based response\nmodel: local"]
```

### Implementation Pattern
```python
async def execute_deep_dive(tx, rules) -> DeepDiveResponse:
    # Tier 1: Primary model
    try:
        result = await call_gemini(primary_model, prompt, timeout=12)
        log.info(f"gemini_success model=primary tx_id={tx.id}")
        return parse_response(result, source="gemini_ai", model=primary_model)
    except (TimeoutError, APIError) as e:
        log.warning(f"primary_failover tx_id={tx.id} error={e}")

    # Tier 2: Fallback model
    try:
        result = await call_gemini(fallback_model, prompt, timeout=12)
        log.info(f"gemini_success model=fallback tx_id={tx.id}")
        return parse_response(result, source="gemini_ai", model=fallback_model)
    except (TimeoutError, APIError) as e:
        log.warning(f"fallback_failover tx_id={tx.id} error={e}")

    # Tier 3: Local rule-based
    log.warning(f"local_fallback tx_id={tx.id}")
    return generate_local_explanation(tx, rules)
```

---

## Pattern 2: Async I/O for Concurrency (Performance)

### Design
- All Gemini API calls use `async/await` (non-blocking I/O)
- Database operations use SQLModel with synchronous SQLite (SQLite doesn't benefit from async)
- FastAPI async route handlers allow concurrent request processing on single worker

```mermaid
sequenceDiagram
    participant C1 as Dashboard Request 1
    participant C2 as Dashboard Request 2
    participant API as FastAPI (async)
    participant DB as SQLite
    participant AI as Gemini API

    C1->>API: GET /transactions/{id}/deepdive
    API->>AI: await call_gemini() [non-blocking]
    C2->>API: GET /transactions
    API->>DB: fetch_transactions() [sync but fast]
    DB-->>API: 1000 records
    API-->>C2: JSON response (< 500ms)
    AI-->>API: AI analysis (< 12s)
    API-->>C1: Deep-dive response
```

### Key Rule
- Transaction listing and analytics endpoints stay synchronous (SQLite queries < 500ms)
- Only Gemini calls are async (12s timeout makes async essential)
- `run_in_executor` for blocking DB calls if needed in async context

---

## Pattern 3: Request Logging Middleware (Observability)

### Log Format
Single-line structured format:
```
[2026-04-08T14:30:00] GET /transactions 200 142ms
[2026-04-08T14:30:01] GET /transactions/42/deepdive 200 3241ms
[2026-04-08T14:30:02] POST /synthesis/generate 200 2847ms
[2026-04-08T14:30:03] GET /analytics/summary 200 89ms
```

### Middleware Design
```python
@app.middleware("http")
async def log_requests(request, call_next):
    start = time.time()
    response = await call_next(request)
    duration_ms = int((time.time() - start) * 1000)
    log.info(f"[{timestamp}] {request.method} {request.url.path} {response.status_code} {duration_ms}ms")
    return response
```

### Error Logging (separate from request log)
```
[2026-04-08T14:30:05] ERROR GET /transactions/999/deepdive - Transaction 999 not found
[2026-04-08T14:30:06] WARNING primary_failover tx_id=42 error=TimeoutError
```

---

## Pattern 4: Configuration Loading (Security)

### Load Priority Chain
```mermaid
flowchart LR
    ENV["OS Environment\nVariable"] -->|"Found?"| USE1["Use env value"]
    ENV -->|"Not found"| DOT[".env File"]
    DOT -->|"Found?"| USE2["Use .env value"]
    DOT -->|"Not found"| DEF["Default Value"]
    DEF -->|"No default?\n(API key)"| ERR["Log warning\nUse fallback mode"]
```

### Implementation
```python
from dotenv import load_dotenv
import os

load_dotenv()  # Load .env file (env vars take priority)

class AppConfig:
    gemini_api_key = os.getenv("GEMINI_API_KEY")  # None = fallback mode
    gemini_primary_model = os.getenv("GEMINI_PRIMARY_MODEL", "gemini-3.1-pro")
    gemini_fallback_model = os.getenv("GEMINI_FALLBACK_MODEL", "gemini-2.5-flash")
    gemini_timeout = int(os.getenv("GEMINI_TIMEOUT_SECONDS", "12"))
    database_url = os.getenv("DATABASE_URL", "sqlite:///fraudshield.db")
```

### Sensitive Data Masking
- API key never logged (masked as `***` if referenced)
- Gemini prompt/response content never logged
- Only model name, response time, and status logged

---

## Pattern 5: API Documentation (Swagger UI)

- FastAPI auto-generates OpenAPI docs at `/docs` (Swagger UI)
- Always enabled (development tool — no public exposure)
- Provides interactive testing for all endpoints
- No additional configuration needed (FastAPI default)
