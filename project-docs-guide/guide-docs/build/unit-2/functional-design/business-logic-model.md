# Business Logic Model — Unit 2: Backend REST & AI Integrations

## Overview

Unit 2 exposes the Core Engine (Unit 1) via FastAPI REST endpoints and integrates with Google Gemini for AI-powered deep-dive analysis of flagged transactions. It acts as the central orchestration layer between the data tier and the dashboard frontend.

---

## Orchestration Flow Diagram

```mermaid
flowchart TD
    subgraph API["FastAPI Router Layer"]
        health["GET /health"]
        synth["POST /synthesis/generate"]
        txList["GET /transactions"]
        txAnalytics["GET /analytics/summary"]
        deepDive["GET /transactions/{id}/deepdive"]
    end

    subgraph ORC["Orchestrator Service"]
        initGen["init_generation()"]
        fetchEval["fetch_and_evaluate_all()"]
        computeAnalytics["compute_analytics()"]
        requestInvestigation["request_investigation(id)"]
    end

    subgraph CORE["Unit 1: Core Engine"]
        synthesizer["DataSynthesizer"]
        ruleEngine["RuleEngine"]
        models["SQLModel Repository"]
    end

    subgraph AI["Gemini AI Service"]
        promptBuilder["PromptBuilder"]
        geminiClient["GeminiClient"]
        fallbackGen["FallbackExplanationGenerator"]
    end

    subgraph EXT["External"]
        geminiAPI>"Google Gemini API"]
        sqliteDB[("SQLite DB")]
    end

    %% API to Orchestrator
    synth --> initGen
    txList --> fetchEval
    txAnalytics --> computeAnalytics
    deepDive --> requestInvestigation

    %% Orchestrator to Core
    initGen --> |"1. Clear DB"| models
    initGen --> |"2. Generate 1000 txns"| synthesizer
    initGen --> |"3. Bulk insert"| models
    initGen --> |"4. Evaluate all"| ruleEngine

    fetchEval --> |"1. Fetch all"| models
    fetchEval --> |"2. Evaluate each"| ruleEngine

    computeAnalytics --> |"Query aggregates"| models

    %% Investigation flow
    requestInvestigation --> |"1. Fetch tx"| models
    requestInvestigation --> |"2. Try AI"| promptBuilder
    promptBuilder --> geminiClient
    geminiClient --> geminiAPI
    requestInvestigation --> |"3. Fallback if AI fails"| fallbackGen

    %% Data layer
    models --> sqliteDB
```

---

## Business Logic Flows

### Flow 1: Data Synthesis & Evaluation Pipeline

**Trigger**: `POST /synthesis/generate`

```
1. Clear ALL existing records from transactions and rule_exceptions tables
2. Call DataSynthesizer.generate_transactions(count=1000)
3. Bulk insert all 1,000 Transaction records into SQLite
4. For each transaction:
   a. Call RuleEngine.evaluate_transaction(tx)
   b. Persist computed_risk_score and rule_exceptions
5. Commit all changes atomically
6. Return success response with generation metadata:
   - total_generated: 1000
   - total_flagged: count where risk_score > 0
   - timestamp: generation timestamp
```

**Business Rules**:
- This is always a FULL RESET — existing data is wiped before generation
- All 1,000 transactions must be evaluated before returning success
- If any step fails, the entire operation should rollback (atomic)

### Flow 2: Transaction Retrieval with Filtering

**Trigger**: `GET /transactions?risk_level=...&date_from=...&date_to=...&category=...`

```
1. Parse query parameters:
   - risk_level: Optional[str] — "low", "medium", "high", "critical"
   - date_from: Optional[datetime] — filter start date
   - date_to: Optional[datetime] — filter end date  
   - category: Optional[str] — merchant category name
2. Build SQLAlchemy query with applied filters
3. Map risk_level filter to score ranges:
   - "low": 0-25
   - "medium": 26-50
   - "high": 51-75
   - "critical": 76-100
4. Execute query (no pagination — return full dataset)
5. For each transaction, include:
   - All transaction fields
   - computed_risk_score
   - risk_level label (derived from score)
   - list of tripped rule names
6. Return full array as JSON
```

### Flow 3: Analytics Aggregation (On-the-fly)

**Trigger**: `GET /analytics/summary`

```
1. Query SQLite for all transactions (no caching — real-time)
2. Compute aggregations:
   a. fraud_rate: percentage of transactions with risk_score > 0
   b. category_breakdown: count of flagged transactions per merchant_category
   c. risk_distribution: count of transactions in each risk band (low/medium/high/critical)
   d. top_flagged_merchants: top 10 merchant categories by total flagged count
   e. average_risk_score: mean risk score across all transactions
   f. hourly_distribution: count of flagged transactions per hour of day
3. Return structured analytics JSON
```

### Flow 4: Gemini AI Deep-Dive Investigation

**Trigger**: `GET /transactions/{id}/deepdive`

```
1. Fetch transaction by ID from SQLite (404 if not found)
2. Fetch associated rule_exceptions for this transaction
3. Build structured prompt payload:
   a. Transaction details (amount, time, location, category, type)
   b. List of tripped rules with penalties
   c. Computed risk score
   d. Indian banking/BFSI context instruction
4. Attempt Gemini API call:
   a. Try PRIMARY model (gemini-3.1-pro) first
   b. If primary fails → try FALLBACK model (gemini-2.5-flash)
   c. If both fail → generate LOCAL rule-based explanation
5. Parse Gemini response into structured format:
   a. risk_assessment: overall risk summary
   b. pattern_explanation: why this transaction was flagged
   c. similar_patterns: known fraud patterns matching this transaction
   d. recommendation: actionable next step for the compliance team
6. Return structured deep-dive response
```

**Fallback Logic (when Gemini is unavailable)**:
```
1. Generate rule-based explanation from tripped rules
2. Map each rule to a predefined explanation template:
   - HighValue → "Transaction amount ₹{amount} exceeds the ₹50,000 threshold..."
   - UnusualHours → "Transaction occurred at {hour}:{minute} during off-hours (midnight-5AM)..."
   - VelocityCheck → "Rapid transaction detected from terminal {terminal_id}..."
   - GeographicAnomaly → "Transaction from unrecognized location: {city}..."
   - CategoryMismatch → "Transaction category '{category}' flagged as high-risk..."
3. Combine templates into a structured response
4. Mark response as "rule_based_fallback" (not AI-generated)
```

---

## API Configuration Management

### Environment Variable Strategy

```
Priority: OS Environment Variable → .env File → Default Values

Variables:
- GEMINI_API_KEY: str (required — no default)
- GEMINI_PRIMARY_MODEL: str (default: "gemini-3.1-pro")
- GEMINI_FALLBACK_MODEL: str (default: "gemini-2.5-flash")
- GEMINI_TIMEOUT_SECONDS: int (default: 12)
- DATABASE_URL: str (default: "sqlite:///fraudshield.db")
- API_HOST: str (default: "0.0.0.0")
- API_PORT: int (default: 8000)
```

---

## Error Handling Strategy

| Error Scenario | HTTP Code | Response |
|---|---|---|
| Transaction not found | 404 | `{"detail": "Transaction {id} not found"}` |
| Gemini API timeout (primary) | N/A | Silent failover to fallback model |
| Gemini API timeout (fallback) | N/A | Silent failover to local explanation |
| Both Gemini + fallback fail | 200 | Return local rule-based explanation with `source: "fallback"` |
| Database connection error | 500 | `{"detail": "Database connection failed"}` |
| No data generated yet | 200 | Return empty array with `{"count": 0, "transactions": []}` |
| Invalid filter parameter | 422 | FastAPI automatic validation error |
