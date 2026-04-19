"""Local rule-based fallback explanation generator (BR-FALLBACK-001/002).

Used when both Gemini primary and fallback models are unavailable.
"""

from core.models import Transaction, TransactionRuleException
from api.schemas import DeepDiveResponse, derive_risk_level


# --- Rule explanation templates (BR-FALLBACK-001) ---

RULE_TEMPLATES: dict[str, str] = {
    "High Value": (
        "This transaction of ₹{amount} significantly exceeds the ₹50,000 "
        "high-value threshold, which is a common indicator of potential money "
        "laundering or unauthorized large transfers in Indian banking."
    ),
    "Unusual Hours": (
        "This transaction was initiated at {hour}:{minute} IST, falling within "
        "the suspicious midnight-to-5AM window. Legitimate banking activity "
        "rarely occurs during these hours in India."
    ),
    "Velocity Check": (
        "Rapid successive transactions detected from terminal {terminal_id}. "
        "This pattern is consistent with card skimming or automated fraudulent "
        "transaction attempts."
    ),
    "Geographic Anomaly": (
        "Transaction originated from an unrecognized location ({city}). "
        "Geographic anomalies suggest potential card-not-present fraud or "
        "compromised credentials used from an unfamiliar region."
    ),
    "Category Mismatch": (
        "Transaction categorized under '{category}' which is flagged as a "
        "high-risk merchant category. Cryptocurrency transactions in particular "
        "require enhanced due diligence per RBI guidelines."
    ),
}

# --- Recommendation templates (BR-FALLBACK-002) ---

RECOMMENDATION_TEMPLATES: dict[str, str] = {
    "low": "Monitor — No immediate action required. Continue standard surveillance.",
    "medium": (
        "Review — Manual review recommended within 24 hours. "
        "Verify transaction with cardholder."
    ),
    "high": (
        "Investigate — Priority investigation required. "
        "Contact cardholder immediately and consider temporary hold."
    ),
    "critical": (
        "Escalate — Immediate escalation to fraud team. "
        "Block card and initiate formal investigation per RBI Fraud Monitoring guidelines."
    ),
}


def _format_template(rule_name: str, tx: Transaction) -> str:
    """Fill a rule template with transaction-specific values."""
    template = RULE_TEMPLATES.get(rule_name)
    if template is None:
        return f"Rule '{rule_name}' was triggered for this transaction."
    return template.format(
        amount=f"{tx.amount_inr:,.2f}",
        hour=f"{tx.transaction_timestamp.hour:02d}",
        minute=f"{tx.transaction_timestamp.minute:02d}",
        terminal_id=tx.terminal_id or "N/A",
        city=tx.location_city,
        category=tx.merchant_category,
    )


def generate_fallback_explanation(
    tx: Transaction,
    rule_exceptions: list[TransactionRuleException],
) -> DeepDiveResponse:
    """Build a structured deep-dive response from tripped rules (no AI)."""

    explanations = [
        _format_template(exc.tripped_rule_name, tx)
        for exc in rule_exceptions
    ]

    risk_level = derive_risk_level(tx.computed_risk_score)
    recommendation = RECOMMENDATION_TEMPLATES.get(risk_level, RECOMMENDATION_TEMPLATES["low"])

    similar_patterns = [exc.tripped_rule_name for exc in rule_exceptions]

    return DeepDiveResponse(
        transaction_id=tx.id if tx.id is not None else 0,
        risk_assessment=(
            f"Transaction flagged with risk score {tx.computed_risk_score}/100 "
            f"({risk_level} risk). {len(rule_exceptions)} rule(s) triggered."
        ),
        pattern_explanation=" ".join(explanations) if explanations else "No specific patterns detected.",
        similar_patterns=similar_patterns,
        recommendation=recommendation,
        analysis_source="rule_based_fallback",
        model_used="local",
    )
