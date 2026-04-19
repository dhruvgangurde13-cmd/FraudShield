# Business Rules — Unit 2: Backend REST & AI Integrations

## Overview

This document defines the validation rules, constraints, and business policies governing the FastAPI backend and Gemini AI integration layer.

---

## API Endpoint Rules

### BR-API-001: Health Check
- `GET /health` must always return `200 OK` with `{"status": "healthy"}` if the server is running
- No authentication required
- No database check required (pure liveness probe)

### BR-API-002: Data Synthesis (Full Reset)
- `POST /synthesis/generate` MUST clear all existing data before generating
- Exactly 1,000 transactions must be generated per invocation
- All transactions must be evaluated against the rule engine before returning
- Operation must be atomic — if any step fails, rollback entirely
- Response must include generation metadata (total generated, total flagged, timestamp)

### BR-API-003: Transaction Listing
- `GET /transactions` returns ALL transactions (no pagination)
- Supports optional filters: `risk_level`, `date_from`, `date_to`, `category`
- If no filters provided, return complete dataset
- Each transaction must include its computed `risk_level` label derived from score
- Each transaction must include its list of `tripped_rules`

### BR-API-004: Analytics Computation
- `GET /analytics/summary` computes ALL aggregations in real-time (no caching)
- Must include: fraud rate %, category breakdown, risk distribution, top 10 merchants, average score, hourly distribution
- If no data exists, return zero-value aggregates (not an error)

### BR-API-005: Deep-Dive Analysis
- `GET /transactions/{id}/deepdive` triggers AI-powered analysis
- Transaction must exist in database (404 if not found)
- Must attempt primary Gemini model first, fallback second, local third

---

## Risk Level Classification Rules

### BR-RISK-001: Score-to-Level Mapping
| Risk Level | Score Range | Color Code |
|------------|------------|------------|
| Low | 0 - 25 | Green |
| Medium | 26 - 50 | Yellow |
| High | 51 - 75 | Orange |
| Critical | 76 - 100 | Red |

- Score of exactly 0 = "low" (no rules tripped, but still classified)
- Score boundaries are inclusive on the lower end, inclusive on the upper end
- This classification is computed at API layer, NOT stored in the database

---

## Gemini AI Integration Rules

### BR-GEM-001: Model Selection Priority
```
1. PRIMARY: gemini-3.1-pro (configurable via GEMINI_PRIMARY_MODEL)
2. FALLBACK: gemini-2.5-flash (configurable via GEMINI_FALLBACK_MODEL)
3. LOCAL: Rule-based explanation generator (always available)
```

### BR-GEM-002: Failover Chain
```mermaid
flowchart TD
    Start["Deep-Dive Request"] --> TryPrimary["Try Primary Model"]
    TryPrimary -->|Success| ReturnAI["Return AI Analysis\nsource: gemini_ai\nmodel: primary"]
    TryPrimary -->|Timeout/Error| TryFallback["Try Fallback Model"]
    TryFallback -->|Success| ReturnFB["Return AI Analysis\nsource: gemini_ai\nmodel: fallback"]
    TryFallback -->|Timeout/Error| LocalGen["Generate Local Explanation"]
    LocalGen --> ReturnLocal["Return Explanation\nsource: rule_based_fallback\nmodel: local"]
```

### BR-GEM-003: Timeout Policy
- Each Gemini API call has a 12-second timeout (configurable via `GEMINI_TIMEOUT_SECONDS`)
- Timeout triggers automatic failover to next level in the chain
- No retries on the same model — fail fast, fall through

### BR-GEM-004: API Key Management
- API key loaded with priority: Environment Variable → `.env` file → Error
- If no API key is configured, deep-dive endpoint must return local fallback (never crash)
- API key must never appear in logs or error responses

### BR-GEM-005: Prompt Engineering Rules
- System instruction must establish the AI as an "Indian BFSI Fraud Analysis Expert"
- Transaction context must include: amount in ₹, timestamp, location, category, transfer type
- Tripped rules and penalties must be listed explicitly
- Response format must be structured (risk assessment, pattern explanation, similar patterns, recommendation)
- Maximum input token limit: keep prompt under 2,000 tokens

### BR-GEM-006: Response Parsing
- Gemini response must be parsed into the structured `DeepDiveResponse` format
- If response cannot be parsed into structured format, treat as fallback scenario
- All responses must include `analysis_source` field indicating origin

---

## Data Layer Rules

### BR-DATA-001: Database Initialization
- On application startup, check if SQLite file exists
- If not, create database schema using SQLModel metadata
- Database file location: configurable via `DATABASE_URL` (default: `fraudshield.db` in project root)

### BR-DATA-002: Transaction Queries
- All database queries must use SQLModel/SQLAlchemy ORM (no raw SQL)
- Filter queries must use parameterized conditions (SQL injection prevention inherent in ORM)
- Date range filters use `>=` for start date, `<=` for end date

### BR-DATA-003: Atomic Operations
- Data synthesis (clear + generate + evaluate) must be wrapped in a single database session
- If evaluation fails mid-way, all changes must be rolled back
- No partial data states allowed

---

## Filtering Rules

### BR-FILTER-001: Risk Level Filter
- Accepts values: "low", "medium", "high", "critical" (case-insensitive)
- Maps to score ranges per BR-RISK-001
- Invalid risk level values return 422 validation error

### BR-FILTER-002: Date Range Filter
- `date_from` and `date_to` accept ISO 8601 datetime format
- If only `date_from` provided, filter from that date to present
- If only `date_to` provided, filter from earliest to that date
- If both provided, filter inclusively between both dates

### BR-FILTER-003: Category Filter
- Accepts exact merchant category name (case-insensitive match)
- Valid categories: Groceries, Electronics, Dining, Travel, Crypto, Entertainment, Utility
- Invalid category returns empty result set (not an error)

### BR-FILTER-004: Filter Combination
- All filters are combined with AND logic
- No filter = return all transactions
- Multiple filters narrow the result set progressively

---

## Local Fallback Explanation Templates

### BR-FALLBACK-001: Rule-Based Templates
When Gemini is unavailable, use these templates per rule:

| Rule | Template |
|------|----------|
| High Value | "This transaction of ₹{amount} significantly exceeds the ₹50,000 high-value threshold, which is a common indicator of potential money laundering or unauthorized large transfers in Indian banking." |
| Unusual Hours | "This transaction was initiated at {hour}:{minute} IST, falling within the suspicious midnight-to-5AM window. Legitimate banking activity rarely occurs during these hours in India." |
| Velocity Check | "Rapid successive transactions detected from terminal {terminal_id}. This pattern is consistent with card skimming or automated fraudulent transaction attempts." |
| Geographic Anomaly | "Transaction originated from an unrecognized location ({city}). Geographic anomalies suggest potential card-not-present fraud or compromised credentials used from an unfamiliar region." |
| Category Mismatch | "Transaction categorized under '{category}' which is flagged as a high-risk merchant category. Cryptocurrency transactions in particular require enhanced due diligence per RBI guidelines." |

### BR-FALLBACK-002: Recommendation Templates
| Risk Level | Recommendation |
|------------|---------------|
| Low (0-25) | "Monitor — No immediate action required. Continue standard surveillance." |
| Medium (26-50) | "Review — Manual review recommended within 24 hours. Verify transaction with cardholder." |
| High (51-75) | "Investigate — Priority investigation required. Contact cardholder immediately and consider temporary hold." |
| Critical (76-100) | "Escalate — Immediate escalation to fraud team. Block card and initiate formal investigation per RBI Fraud Monitoring guidelines." |
