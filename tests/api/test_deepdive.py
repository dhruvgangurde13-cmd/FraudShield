"""Tests for POST /analyze-transaction endpoint."""


from unittest.mock import patch, AsyncMock
from api.schemas import DeepDiveResponse


def _mock_deep_dive_response(tx_id: int) -> DeepDiveResponse:
    """Create a mock DeepDiveResponse."""
    return DeepDiveResponse(
        transaction_id=tx_id,
        risk_assessment="High risk transaction detected.",
        pattern_explanation="Multiple fraud indicators present.",
        similar_patterns=["High Value", "Unusual Hours"],
        recommendation="Investigate immediately.",
        analysis_source="gemini_ai",
        model_used="gemini-3.1-pro-preview",
    )


def test_deepdive_success(seeded_client):
    """Deep-dive on existing transaction should return analysis."""
    with patch(
        "api.services.orchestrator.execute_deep_dive",
        new_callable=AsyncMock,
        return_value=_mock_deep_dive_response(4),
    ):
        response = seeded_client.post("/analyze-transaction", json={"transaction_id": 4})
        assert response.status_code == 200
        data = response.json()
        assert data["transaction_id"] == 4
        assert data["analysis_source"] == "gemini_ai"
        assert "risk_assessment" in data
        assert "recommendation" in data


def test_deepdive_not_found(seeded_client):
    """Deep-dive on nonexistent transaction should return 404."""
    response = seeded_client.post("/analyze-transaction", json={"transaction_id": 999})
    assert response.status_code == 404
    assert "999" in response.json()["detail"]


def test_deepdive_fallback_when_no_api_key(seeded_client):
    """With no API key, deep-dive should use local fallback."""
    with patch("api.ai_service.config") as mock_config:
        mock_config.gemini_api_key = None
        mock_config.gemini_timeout_seconds = 12
        response = seeded_client.post("/analyze-transaction", json={"transaction_id": 4})
        assert response.status_code == 200
        data = response.json()
        assert data["analysis_source"] == "rule_based_fallback"
        assert data["model_used"] == "local"
