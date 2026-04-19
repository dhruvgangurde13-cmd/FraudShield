"""Gemini AI service with 3-tier failover (BR-GEM-001 to BR-GEM-006).

Tier 1: Primary model (gemini-3.1-pro-preview)
Tier 2: Fallback model (gemini-2.5-flash)
Tier 3: Local rule-based explanation
"""

import logging
import asyncio
import json
from typing import Any
from pydantic import BaseModel

from core.models import Transaction, TransactionRuleException
from api.config import config
from api.schemas import DeepDiveResponse
from api.services.fallback import generate_fallback_explanation

log = logging.getLogger("fraudshield.gemini")


class GeminiAnalysisOutput(BaseModel):
    """Structured JSON schema for Gemini response."""
    assessment: str
    explanation: str
    recommendation: str


def _build_prompt(tx: Transaction, rule_exceptions: list[TransactionRuleException]) -> str:
    """Build a structured prompt for Gemini (BR-GEM-005)."""
    rules_text = "\n".join(
        f"  - {exc.tripped_rule_name} (penalty: {exc.penalty_applied})"
        for exc in rule_exceptions
    ) or "  (none)"

    return (
        "You are an Indian BFSI Fraud Analysis Expert. Analyze the following "
        "banking transaction that has been flagged by our automated rule engine.\n\n"
        f"Transaction Details:\n"
        f"  Amount: ₹{tx.amount_inr:,.2f}\n"
        f"  Timestamp: {tx.transaction_timestamp.isoformat()}\n"
        f"  Type: {tx.transfer_type}\n"
        f"  Merchant Category: {tx.merchant_category}\n"
        f"  Location: {tx.location_city}\n"
        f"  Risk Score: {tx.computed_risk_score}/100\n\n"
        f"Tripped Rules:\n{rules_text}"
    )


def _parse_gemini_response(raw_text: str, model: str, tx_id: int) -> DeepDiveResponse:
    """Parse structured JSON Gemini response into DeepDiveResponse (BR-GEM-006)."""
    try:
        parsed = json.loads(raw_text)
    except Exception:
        parsed = {}

    return DeepDiveResponse(
        transaction_id=tx_id,
        risk_assessment=parsed.get("assessment", raw_text[:200]),
        pattern_explanation=parsed.get("explanation", "See full AI analysis."),
        similar_patterns=[],  # Deprecated in this schema map
        recommendation=parsed.get("recommendation", "Manual review recommended."),
        analysis_source="gemini_ai",
        model_used=model,
    )


async def _call_gemini(model_name: str, prompt: str, timeout: int) -> str:
    """Call Gemini API utilizing Structured Outputs."""
    from google import genai
    from google.genai import types

    client = genai.Client(api_key=config.gemini_api_key)

    response = await asyncio.wait_for(
        asyncio.to_thread(
            client.models.generate_content,
            model=model_name,
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=GeminiAnalysisOutput,
            ),
        ),
        timeout=timeout,
    )
    return response.text


async def execute_deep_dive(
    tx: Transaction,
    rule_exceptions: list[TransactionRuleException],
) -> DeepDiveResponse:
    """3-tier failover deep-dive analysis (BR-GEM-002)."""
    tx_id = tx.id if tx.id is not None else 0
    prompt = _build_prompt(tx, rule_exceptions)
    timeout = config.gemini_timeout_seconds

    # Skip Gemini entirely if no API key configured (BR-GEM-004)
    if not config.gemini_api_key:
        log.warning(f"local_fallback tx_id={tx_id} reason=no_api_key")
        return generate_fallback_explanation(tx, rule_exceptions)

    # Tier 1: Primary model
    try:
        raw = await _call_gemini(config.gemini_primary_model, prompt, timeout)
        log.info(f"gemini_success model=primary tx_id={tx_id}")
        return _parse_gemini_response(raw, config.gemini_primary_model, tx_id)
    except Exception as e:
        log.warning(f"primary_failover tx_id={tx_id} error={type(e).__name__}: {e}")

    # Tier 2: Fallback model
    try:
        raw = await _call_gemini(config.gemini_fallback_model, prompt, timeout)
        log.info(f"gemini_success model=fallback tx_id={tx_id}")
        return _parse_gemini_response(raw, config.gemini_fallback_model, tx_id)
    except Exception as e:
        log.warning(f"fallback_failover tx_id={tx_id} error={type(e).__name__}: {e}")

    # Tier 3: Local rule-based
    log.warning(f"local_fallback tx_id={tx_id}")
    return generate_fallback_explanation(tx, rule_exceptions)
