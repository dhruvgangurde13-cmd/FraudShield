"""Tests for GeminiService with mocked API calls (NFR-TEST-002)."""

import pytest
from unittest.mock import patch, AsyncMock, MagicMock
from datetime import datetime

from core.models import Transaction, TransactionRuleException
from api.ai_service import execute_deep_dive, _build_prompt, _parse_gemini_response


@pytest.fixture
def tx_and_rules():
    """Transaction with rule exceptions for testing."""
    tx = Transaction(
        id=42,
        amount_inr=80000.00,
        transaction_timestamp=datetime(2026, 4, 8, 2, 0),
        transfer_type="POS",
        merchant_category="Electronics",
        merchant_code="MC42",
        terminal_id="99XYZ",
        location_city="Mumbai",
        computed_risk_score=60,
    )
    rules = [
        TransactionRuleException(id=1, transaction_id=42, tripped_rule_name="High Value", penalty_applied=15),
        TransactionRuleException(id=2, transaction_id=42, tripped_rule_name="Unusual Hours", penalty_applied=20),
        TransactionRuleException(id=3, transaction_id=42, tripped_rule_name="Velocity Check", penalty_applied=25),
    ]
    return tx, rules


def test_build_prompt_contains_transaction_details(tx_and_rules):
    """Prompt should include amount, location, risk score, and rules."""
    tx, rules = tx_and_rules
    prompt = _build_prompt(tx, rules)
    assert "₹80,000.00" in prompt
    assert "Mumbai" in prompt
    assert "60/100" in prompt
    assert "High Value" in prompt
    assert "Unusual Hours" in prompt
    assert "Indian BFSI" in prompt


import json

def test_parse_gemini_response_structured():
    """Parser should extract structured sections from JSON output."""
    raw = json.dumps({
        "assessment": "This is a high-risk transaction.",
        "explanation": "Multiple rule triggers indicate fraud.",
        "recommendation": "Block card and investigate."
    })
    result = _parse_gemini_response(raw, "gemini-3.1-pro-preview", 42)
    assert result.transaction_id == 42
    assert result.analysis_source == "gemini_ai"
    assert result.model_used == "gemini-3.1-pro-preview"
    assert "high-risk" in result.risk_assessment
    assert "indicate fraud" in result.pattern_explanation


def test_parse_gemini_response_unstructured():
    """Unparseable response should still return a valid DeepDiveResponse."""
    raw = "This is just a plain text response without the expected format."
    result = _parse_gemini_response(raw, "gemini-2.5-flash", 10)
    assert result.transaction_id == 10
    assert result.analysis_source == "gemini_ai"


@pytest.mark.asyncio
async def test_execute_deep_dive_primary_success(tx_and_rules):
    """Primary model success should return gemini_ai source."""
    tx, rules = tx_and_rules
    mock_response = json.dumps({
        "assessment": "High risk.",
        "explanation": "Fraud detected.",
        "recommendation": "Block card."
    })
    with patch("api.ai_service.config") as mock_cfg:
        mock_cfg.gemini_api_key = "fake-key"
        mock_cfg.gemini_primary_model = "gemini-3.1-pro-preview"
        mock_cfg.gemini_fallback_model = "gemini-2.5-flash"
        mock_cfg.gemini_timeout_seconds = 12
        with patch("api.ai_service._call_gemini", new_callable=AsyncMock, return_value=mock_response):
            result = await execute_deep_dive(tx, rules)
            assert result.analysis_source == "gemini_ai"
            assert result.model_used == "gemini-3.1-pro-preview"


@pytest.mark.asyncio
async def test_execute_deep_dive_fallback_on_primary_failure(tx_and_rules):
    """Primary failure should trigger fallback model."""
    tx, rules = tx_and_rules
    mock_response = json.dumps({
        "assessment": "Moderate risk.",
        "explanation": "Some indicators.",
        "recommendation": "Review."
    })
    call_count = 0

    async def mock_call(model, prompt, timeout):
        nonlocal call_count
        call_count += 1
        if call_count == 1:
            raise TimeoutError("Primary timed out")
        return mock_response

    with patch("api.ai_service.config") as mock_cfg:
        mock_cfg.gemini_api_key = "fake-key"
        mock_cfg.gemini_primary_model = "gemini-3.1-pro-preview"
        mock_cfg.gemini_fallback_model = "gemini-2.5-flash"
        mock_cfg.gemini_timeout_seconds = 12
        with patch("api.ai_service._call_gemini", side_effect=mock_call):
            result = await execute_deep_dive(tx, rules)
            assert result.analysis_source == "gemini_ai"
            assert result.model_used == "gemini-2.5-flash"


@pytest.mark.asyncio
async def test_execute_deep_dive_local_fallback(tx_and_rules):
    """Both models failing should trigger local fallback."""
    tx, rules = tx_and_rules
    with patch("api.ai_service.config") as mock_cfg:
        mock_cfg.gemini_api_key = "fake-key"
        mock_cfg.gemini_primary_model = "gemini-3.1-pro-preview"
        mock_cfg.gemini_fallback_model = "gemini-2.5-flash"
        mock_cfg.gemini_timeout_seconds = 12
        with patch(
            "api.ai_service._call_gemini",
            new_callable=AsyncMock,
            side_effect=TimeoutError("Both failed"),
        ):
            result = await execute_deep_dive(tx, rules)
            assert result.analysis_source == "rule_based_fallback"
            assert result.model_used == "local"


@pytest.mark.asyncio
async def test_execute_deep_dive_no_api_key(tx_and_rules):
    """No API key should skip Gemini entirely and use local fallback."""
    tx, rules = tx_and_rules
    with patch("api.ai_service.config") as mock_cfg:
        mock_cfg.gemini_api_key = None
        mock_cfg.gemini_timeout_seconds = 12
        result = await execute_deep_dive(tx, rules)
        assert result.analysis_source == "rule_based_fallback"
        assert result.model_used == "local"
