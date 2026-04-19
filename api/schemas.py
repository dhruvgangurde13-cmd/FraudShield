"""Pydantic response models for the FraudShield REST API."""

from __future__ import annotations
from pydantic import BaseModel


class RuleExceptionResponse(BaseModel):
    """A single tripped fraud detection rule."""
    rule_name: str
    penalty_applied: int


class TransactionResponse(BaseModel):
    """API output wrapping a core Transaction with computed fields."""
    id: int
    amount_inr: float
    transaction_timestamp: str  # ISO 8601 string
    transfer_type: str
    merchant_category: str
    merchant_code: str | None = None
    terminal_id: str | None = None
    ip_address: str | None = None
    location_city: str
    computed_risk_score: int
    risk_level: str  # derived: low / medium / high / critical
    tripped_rules: list[RuleExceptionResponse]


class GenerationResponse(BaseModel):
    """Response after data synthesis completes."""
    total_generated: int
    total_flagged: int
    timestamp: str  # ISO 8601
    status: str  # "success" or "error"


class RiskDistribution(BaseModel):
    """Count of transactions per risk band."""
    low: int = 0
    medium: int = 0
    high: int = 0
    critical: int = 0


class MerchantFlag(BaseModel):
    """Merchant category with flag statistics."""
    merchant_category: str
    flagged_count: int
    avg_risk_score: float


class AnalyticsSummaryResponse(BaseModel):
    """Aggregated fraud analytics computed on-the-fly."""
    fraud_rate_percent: float
    category_breakdown: dict[str, int]
    risk_distribution: RiskDistribution
    top_flagged_merchants: list[MerchantFlag]
    average_risk_score: float
    hourly_distribution: dict[int, int]


class AnalyzeTransactionRequest(BaseModel):
    transaction_id: int

class DeepDiveResponse(BaseModel):
    """Detailed AI-powered or fallback analysis of a transaction."""
    transaction_id: int
    risk_assessment: str
    pattern_explanation: str
    similar_patterns: list[str]
    recommendation: str
    analysis_source: str  # "gemini_ai" or "rule_based_fallback"
    model_used: str  # "gemini-3.1-pro-preview", "gemini-2.5-flash", or "local"


class ErrorResponse(BaseModel):
    """Standard error response."""
    detail: str
    error_code: str | None = None


# --- Utility ---

def derive_risk_level(score: int) -> str:
    """Map numeric risk score to human-readable level (BR-RISK-001)."""
    if score <= 25:
        return "low"
    if score <= 50:
        return "medium"
    if score <= 75:
        return "high"
    return "critical"
