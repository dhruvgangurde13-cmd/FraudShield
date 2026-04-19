"""Tests for FallbackGenerator — local rule-based explanations."""

from datetime import datetime
from core.models import Transaction, TransactionRuleException
from api.services.fallback import generate_fallback_explanation, RULE_TEMPLATES, RECOMMENDATION_TEMPLATES


def _make_tx(**overrides) -> Transaction:
    """Helper to create a Transaction with defaults."""
    defaults = dict(
        id=1,
        amount_inr=75000.00,
        transaction_timestamp=datetime(2026, 4, 8, 2, 30),
        transfer_type="POS",
        merchant_category="Electronics",
        merchant_code="MC01",
        terminal_id="99TRM",
        ip_address=None,
        location_city="Mumbai",
        computed_risk_score=60,
    )
    defaults.update(overrides)
    return Transaction(**defaults)


def test_fallback_high_value():
    """High Value rule should produce amount-specific explanation."""
    tx = _make_tx(amount_inr=80000.00)
    rules = [TransactionRuleException(id=1, transaction_id=1, tripped_rule_name="High Value", penalty_applied=15)]
    result = generate_fallback_explanation(tx, rules)
    assert "₹80,000.00" in result.pattern_explanation
    assert "50,000" in result.pattern_explanation
    assert result.analysis_source == "rule_based_fallback"
    assert result.model_used == "local"


def test_fallback_unusual_hours():
    """Unusual Hours rule should reference the transaction time."""
    tx = _make_tx(transaction_timestamp=datetime(2026, 4, 8, 3, 15))
    rules = [TransactionRuleException(id=1, transaction_id=1, tripped_rule_name="Unusual Hours", penalty_applied=20)]
    result = generate_fallback_explanation(tx, rules)
    assert "03:15" in result.pattern_explanation
    assert "midnight" in result.pattern_explanation.lower()


def test_fallback_velocity_check():
    """Velocity Check rule should reference the terminal ID."""
    tx = _make_tx(terminal_id="99ABC")
    rules = [TransactionRuleException(id=1, transaction_id=1, tripped_rule_name="Velocity Check", penalty_applied=25)]
    result = generate_fallback_explanation(tx, rules)
    assert "99ABC" in result.pattern_explanation


def test_fallback_geographic_anomaly():
    """Geographic Anomaly rule should reference the location."""
    tx = _make_tx(location_city="Unknown")
    rules = [TransactionRuleException(id=1, transaction_id=1, tripped_rule_name="Geographic Anomaly", penalty_applied=35)]
    result = generate_fallback_explanation(tx, rules)
    assert "Unknown" in result.pattern_explanation


def test_fallback_category_mismatch():
    """Category Mismatch rule should reference the merchant category."""
    tx = _make_tx(merchant_category="Crypto")
    rules = [TransactionRuleException(id=1, transaction_id=1, tripped_rule_name="Category Mismatch", penalty_applied=5)]
    result = generate_fallback_explanation(tx, rules)
    assert "Crypto" in result.pattern_explanation


def test_fallback_multiple_rules():
    """Multiple rules should produce combined explanation."""
    tx = _make_tx(computed_risk_score=60)
    rules = [
        TransactionRuleException(id=1, transaction_id=1, tripped_rule_name="High Value", penalty_applied=15),
        TransactionRuleException(id=2, transaction_id=1, tripped_rule_name="Unusual Hours", penalty_applied=20),
        TransactionRuleException(id=3, transaction_id=1, tripped_rule_name="Velocity Check", penalty_applied=25),
    ]
    result = generate_fallback_explanation(tx, rules)
    assert result.transaction_id == 1
    assert len(result.similar_patterns) == 3
    assert "High Value" in result.similar_patterns
    assert "60/100" in result.risk_assessment


def test_fallback_recommendation_by_risk_level():
    """Recommendation should match risk level per BR-FALLBACK-002."""
    # Low risk
    tx_low = _make_tx(computed_risk_score=10)
    result_low = generate_fallback_explanation(tx_low, [])
    assert "Monitor" in result_low.recommendation

    # Critical risk
    tx_crit = _make_tx(computed_risk_score=90)
    rules = [TransactionRuleException(id=1, transaction_id=1, tripped_rule_name="High Value", penalty_applied=15)]
    result_crit = generate_fallback_explanation(tx_crit, rules)
    assert "Escalate" in result_crit.recommendation


def test_fallback_no_rules():
    """Transaction with no tripped rules should still produce valid response."""
    tx = _make_tx(computed_risk_score=0)
    result = generate_fallback_explanation(tx, [])
    assert result.analysis_source == "rule_based_fallback"
    assert "No specific patterns" in result.pattern_explanation


def test_fallback_unknown_rule():
    """Unknown rule name should produce a generic explanation."""
    tx = _make_tx()
    rules = [TransactionRuleException(id=1, transaction_id=1, tripped_rule_name="FutureRule", penalty_applied=10)]
    result = generate_fallback_explanation(tx, rules)
    assert "FutureRule" in result.pattern_explanation


def test_all_rule_templates_defined():
    """All 5 expected rules should have templates."""
    expected = ["High Value", "Unusual Hours", "Velocity Check", "Geographic Anomaly", "Category Mismatch"]
    for rule in expected:
        assert rule in RULE_TEMPLATES


def test_all_recommendation_levels_defined():
    """All 4 risk levels should have recommendation templates."""
    for level in ("low", "medium", "high", "critical"):
        assert level in RECOMMENDATION_TEMPLATES
