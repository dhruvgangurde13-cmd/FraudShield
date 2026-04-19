# Tech Stack Decisions — Unit 2: Backend REST & AI Integrations

## Finalized Dependencies

### Core Framework
| Package | Version | Purpose |
|---------|---------|---------|
| **FastAPI** | ≥ 0.115.0 | Async REST API framework with automatic OpenAPI docs, Pydantic validation. Standard install bundles uvicorn. |
| **python-dotenv** | ≥ 1.1.0 | Load .env file for configuration (Gemini API key, model names) |

### AI Integration
| Package | Version | Purpose |
|---------|---------|---------|
| **google-genai** | ≥ 1.0.0 | Official Google Generative AI SDK for Gemini API calls |

### Testing (shared with Unit 1)
| Package | Version | Purpose |
|---------|---------|---------|
| **pytest** | ≥ 8.0.0 | Test framework (already installed) |
| **pytest-cov** | ≥ 4.1.0 | Coverage reporting (already installed) |
| **httpx** | ≥ 0.28.0 | Required by FastAPI TestClient for API endpoint testing |

### Logging
| Package | Version | Purpose |
|---------|---------|---------|
| **Python logging** | stdlib | Standard library logging — no external dependency needed |

---

## Architecture Decisions

### AD-001: Async Single Worker
- **Decision**: Run FastAPI with single async worker using `fastapi dev` / `fastapi run` (uvicorn bundled via FastAPI standard install)
- **Rationale**: 4GB RAM constraint makes multi-worker impractical. Async allows concurrent handling of I/O-bound operations (Gemini calls, SQLite queries) without extra processes. No need for explicit uvicorn dependency.
- **Rejected**: Multi-worker uvicorn (too much RAM), synchronous handlers (blocks during Gemini calls)

### AD-002: Google GenAI SDK
- **Decision**: Use `google-genai` official SDK for Gemini integration
- **Rationale**: Official Google library with built-in retry logic, type safety, and structured output support. Simplest integration path.
- **Rejected**: Raw REST calls to Gemini API (more boilerplate, no built-in features), LangChain (too heavy for this use case)

### AD-003: python-dotenv for Configuration
- **Decision**: Use python-dotenv to load .env file, with OS env vars taking priority
- **Rationale**: Simple, lightweight, widely-used pattern. No need for heavy config frameworks.
- **Rejected**: pydantic-settings (adds dependency complexity), YAML config (overkill for flat key-value config)

### AD-004: Open CORS
- **Decision**: Allow all origins via FastAPI CORS middleware
- **Rationale**: Application runs entirely on localhost. No public internet exposure.
- **Rejected**: Restricted CORS (adds unnecessary config overhead for local dev)

### AD-005: Mocked Gemini Tests
- **Decision**: All Gemini API calls mocked in tests using unittest.mock
- **Rationale**: Tests must be fast, free, and network-independent. No API key required for CI/testing.
- **Rejected**: Real API integration tests (slow, costly, flaky due to network), VCR cassettes (complex setup)

---

## Updated requirements.txt Projection

```text
# Unit 1 (existing)
sqlmodel>=0.0.16
pytest>=8.0.0
pytest-cov>=4.1.0
Faker>=24.0.0

# Unit 2 (new)
fastapi>=0.115.0
python-dotenv>=1.1.0
google-genai>=1.0.0
httpx>=0.28.0
```
