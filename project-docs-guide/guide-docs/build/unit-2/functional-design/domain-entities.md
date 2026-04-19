# Domain Entities — Unit 2: Backend REST & AI Integrations

## Overview

Unit 2 introduces API-layer domain entities that extend the Unit 1 core models (Transaction, TransactionRuleException) into REST-compatible request/response schemas using Pydantic.

---

## Entity Relationship Diagram

```mermaid
classDiagram
    class TransactionResponse {
        +int id
        +float amount_inr
        +datetime transaction_timestamp
        +str transfer_type
        +str merchant_category
        +Optional~str~ merchant_code
        +Optional~str~ terminal_id
        +Optional~str~ ip_address
        +str location_city
        +int computed_risk_score
        +str risk_level
        +List~RuleExceptionResponse~ tripped_rules
    }

    class RuleExceptionResponse {
        +str rule_name
        +int penalty_applied
    }

    class GenerationResponse {
        +int total_generated
        +int total_flagged
        +str timestamp
        +str status
    }

    class AnalyticsSummaryResponse {
        +float fraud_rate_percent
        +Dict~str_int~ category_breakdown
        +RiskDistribution risk_distribution
        +List~MerchantFlag~ top_flagged_merchants
        +float average_risk_score
        +Dict~int_int~ hourly_distribution
    }

    class RiskDistribution {
        +int low
        +int medium
        +int high
        +int critical
    }

    class MerchantFlag {
        +str merchant_category
        +int flagged_count
        +float avg_risk_score
    }

    class DeepDiveRequest {
        +int transaction_id
    }

    class DeepDiveResponse {
        +int transaction_id
        +str risk_assessment
        +str pattern_explanation
        +List~str~ similar_patterns
        +str recommendation
        +str analysis_source
        +str model_used
    }

    class GeminiPromptPayload {
        +str system_instruction
        +str transaction_context
        +List~str~ tripped_rules
        +int risk_score
        +str analysis_request
    }

    class AppConfig {
        +str gemini_api_key
        +str gemini_primary_model
        +str gemini_fallback_model
        +int gemini_timeout_seconds
        +str database_url
        +str api_host
        +int api_port
    }

    class ErrorResponse {
        +str detail
        +Optional~str~ error_code
    }

    TransactionResponse "1" --> "*" RuleExceptionResponse : tripped_rules
    AnalyticsSummaryResponse "1" --> "1" RiskDistribution : risk_distribution
    AnalyticsSummaryResponse "1" --> "*" MerchantFlag : top_flagged_merchants
    DeepDiveResponse ..> GeminiPromptPayload : generated from
```

---

## Entity Details

### TransactionResponse
**Purpose**: API output schema wrapping the core Transaction model with computed fields.

| Field | Type | Source | Description |
|-------|------|--------|-------------|
| id | int | DB | Primary key |
| amount_inr | float | DB | Transaction amount in ₹ |
| transaction_timestamp | datetime | DB | When the transaction occurred |
| transfer_type | str | DB | "POS" or "ONLINE" |
| merchant_category | str | DB | Category of merchant |
| merchant_code | Optional[str] | DB | POS merchant code |
| terminal_id | Optional[str] | DB | POS terminal identifier |
| ip_address | Optional[str] | DB | Online transaction IP |
| location_city | str | DB | Transaction city |
| computed_risk_score | int | Evaluated | 0-100 risk score |
| risk_level | str | **Derived** | Computed from score: low/medium/high/critical |
| tripped_rules | List[RuleExceptionResponse] | DB+Evaluated | List of triggered fraud rules |

**Risk Level Derivation**:
```python
def derive_risk_level(score: int) -> str:
    if score <= 25: return "low"
    if score <= 50: return "medium"  
    if score <= 75: return "high"
    return "critical"
```

### GenerationResponse
**Purpose**: Response after data synthesis completes.

| Field | Type | Description |
|-------|------|-------------|
| total_generated | int | Always 1000 |
| total_flagged | int | Count where risk_score > 0 |
| timestamp | str | ISO 8601 generation time |
| status | str | "success" or "error" |

### AnalyticsSummaryResponse
**Purpose**: Aggregated fraud analytics computed on-the-fly.

| Field | Type | Description |
|-------|------|-------------|
| fraud_rate_percent | float | % of transactions with risk > 0 |
| category_breakdown | Dict[str, int] | Flagged count per category |
| risk_distribution | RiskDistribution | Count per risk band |
| top_flagged_merchants | List[MerchantFlag] | Top 10 by flag count |
| average_risk_score | float | Mean score across all transactions |
| hourly_distribution | Dict[int, int] | Flagged count per hour (0-23) |

### DeepDiveResponse
**Purpose**: Detailed AI-powered or fallback analysis of a flagged transaction.

| Field | Type | Description |
|-------|------|-------------|
| transaction_id | int | The analyzed transaction |
| risk_assessment | str | Overall risk summary paragraph |
| pattern_explanation | str | Why this transaction was flagged |
| similar_patterns | List[str] | Known fraud patterns that match |
| recommendation | str | Actionable next step for compliance |
| analysis_source | str | "gemini_ai" or "rule_based_fallback" |
| model_used | str | "gemini-3.1-pro", "gemini-2.5-flash", or "local" |

### GeminiPromptPayload
**Purpose**: Internal structured payload sent to Gemini API (not exposed via REST).

| Field | Type | Description |
|-------|------|-------------|
| system_instruction | str | BFSI fraud analysis expert context |
| transaction_context | str | Formatted transaction details |
| tripped_rules | List[str] | Rule names that fired |
| risk_score | int | Computed risk score |
| analysis_request | str | Instruction for structured output |

### AppConfig
**Purpose**: Application configuration loaded from env vars + .env file.

| Field | Type | Default | Description |
|-------|------|---------|-------------|
| gemini_api_key | str | *(required)* | Google Gemini API key |
| gemini_primary_model | str | "gemini-3.1-pro" | Primary AI model |
| gemini_fallback_model | str | "gemini-2.5-flash" | Fallback AI model |
| gemini_timeout_seconds | int | 12 | API call timeout |
| database_url | str | "sqlite:///fraudshield.db" | SQLite path |
| api_host | str | "0.0.0.0" | Server host |
| api_port | int | 8000 | Server port |
