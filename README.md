# 🛡️ FraudShield — AI-Powered Fraud Detection Dashboard

A full-stack fraud detection system featuring a **FastAPI backend** with **Google Gemini AI deep-dive analysis** and an interactive **Streamlit dashboard** for real-time operational monitoring.

---

## 📐 Architecture

```
FraudShield/
├── core/                  # Unit 1 — Core Detection Engine
│   ├── models.py          # SQLModel transaction schema
│   ├── engine.py          # Risk scoring engine
│   ├── rules.py           # 8 fraud detection rules
│   └── synthesizer.py     # Synthetic transaction generator
│
├── api/                   # Unit 2 — FastAPI REST Backend
│   ├── main.py            # App entry point (CORS, middleware, routers)
│   ├── config.py          # Environment configuration
│   ├── schemas.py         # Pydantic response models
│   ├── middleware.py      # Request logging
│   ├── routes/            # API endpoints (health, synthesis, transactions, analytics)
│   └── services/
│       ├── orchestrator.py    # Business logic flows
│       ├── gemini_service.py  # 3-tier AI failover
│       └── fallback.py        # Local rule-based explanations
│
├── dashboard/             # Unit 3 — Streamlit Frontend
│   ├── app.py             # Main UI with caching & filters
│   ├── api_client.py      # HTTP client for the FastAPI backend
│   └── components.py      # Plotly charts with dark-mode styling
│
└── tests/                 # Full TDD test suite (≥90% coverage)
    ├── core/              # Unit 1 tests (7 tests)
    ├── api/               # Unit 2 tests (37 tests, 97% coverage)
    └── dashboard/         # Unit 3 tests (17 tests, 91% coverage)
```

---

## 🚀 Quick Start

> **Prerequisite:** Python 3.11+ installed and on your PATH.
> Verify with `python --version` (Windows) or `python3 --version` (Mac/Linux).

### 1. Run the Setup Script

The setup script creates a virtual environment (`venv/`), installs all dependencies, and downloads the Playwright browser.

**Windows:**
```powershell
setup_env.bat
```

**macOS / Linux:**
```bash
./setup_env.sh
```

### 2. Activate the Virtual Environment

You must activate `venv` EVERY time you open a new terminal.

**Windows (PowerShell):**
```powershell
venv\Scripts\activate
```

**Windows (Command Prompt):**
```cmd
venv\Scripts\activate.bat
```

**macOS / Linux:**
```bash
source venv/bin/activate
```

You'll see `(venv)` at the start of your prompt when it's active.

### 3. Configure Gemini API Key

**Windows:**
```powershell
copy .env.example .env
notepad .env
```

**macOS / Linux:**
```bash
cp .env.example .env
nano .env    # or use any editor
```

Edit `.env` and add your key from https://aistudio.google.com:
```
GEMINI_API_KEY=your_key_here
```

### 4. Start the Backend API

With venv activated (`(venv)` showing in your prompt):
```bash
python -m uvicorn api.main:app --reload --port 8000
```

### 5. Seed Initial Data (first time only)

In another terminal (don't stop the API):

**Windows (PowerShell):**
```powershell
Invoke-RestMethod -Method POST -Uri http://localhost:8000/synthesis/generate
```

**macOS / Linux (Bash):**
```bash
curl -X POST http://localhost:8000/synthesis/generate
```

Or simply click **"🔄 Synthesize New Data"** in the dashboard sidebar after launching it.

### 6. Launch the Dashboard

Open a THIRD terminal, activate the venv again, then:
```bash
streamlit run dashboard/app.py
```

Open your browser to **http://localhost:8501**

---

## 🔌 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/health` | Health check |
| `POST` | `/synthesis/generate` | Generate 1,000 synthetic transactions |
| `GET` | `/transactions` | List transactions (with filters) |
| `GET` | `/transactions/{id}/deepdive` | Gemini AI deep-dive analysis |
| `GET` | `/analytics/summary` | KPI metrics & chart data |

**Interactive docs**: http://localhost:8000/docs

---

## 🤖 Gemini Deep-Dive (3-Tier Failover)

The AI analysis engine follows a resilient failover chain:

1. **Primary** — `gemini-3.1-pro-preview` via Google AI API (configurable)
2. **Fallback** — `gemini-2.5-flash` (cheaper, faster model)
3. **Local** — Rule-based pattern explanation (works offline, no API key needed)

Each tier activates automatically if the previous one fails or times out.

---

## 🧪 Running Tests

**Windows / Mac / Linux:**
```bash
# All unit tests (fast, no server required)
python -m pytest tests/core tests/api tests/dashboard/test_api_client.py tests/dashboard/test_components.py -v --cov

# Full test suite including E2E (requires running servers)
python -m pytest tests/ -v
```

---

## ⚙️ Configuration

| Variable | Default | Description |
|----------|---------|-------------|
| `GEMINI_API_KEY` | *(none)* | Google AI API key |
| `GEMINI_PRIMARY_MODEL` | `gemini-3.1-pro-preview` | Primary model |
| `GEMINI_FALLBACK_MODEL` | `gemini-2.5-flash` | Fallback model |
| `DATABASE_URL` | `sqlite:///./fraudshield.db` | SQLite DB path |
| `API_BASE_URL` | `http://localhost:8000` | Backend URL for dashboard |

---

## 📊 Test Coverage Summary

| Unit | Tests | Coverage |
|------|-------|----------|
| Core Engine | 7 | 98.9% |
| FastAPI Backend | 37 | 97.1% |
| Dashboard | 17 | 91.5% |
| **Total** | **61** | **≥90% ✅** |
