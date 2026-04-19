"""Unit tests for the dashboard APIClient."""

import httpx
from unittest.mock import patch, MagicMock
from dashboard.api_client import APIClient


def test_api_client_fetch_analytics_success(sample_analytics):
    client = APIClient()

    mock_response = MagicMock()
    mock_response.json.return_value = sample_analytics
    mock_response.raise_for_status.return_value = None

    with patch("httpx.Client") as MockClient:
        MockClient.return_value.__enter__ = lambda s: s
        MockClient.return_value.__exit__ = MagicMock(return_value=False)
        MockClient.return_value.get.return_value = mock_response
        res = client.fetch_analytics()
        assert "fraud_rate_percent" in res
        assert res["fraud_rate_percent"] == 15.5


def test_api_client_handles_connection_error():
    client = APIClient()

    with patch("httpx.Client") as MockClient:
        MockClient.return_value.__enter__ = lambda s: s
        MockClient.return_value.__exit__ = MagicMock(return_value=False)
        MockClient.return_value.get.side_effect = httpx.ConnectError("Unreachable")
        res = client.fetch_analytics()
        assert "error" in res
        assert res["error"] == "connection_failed"


def test_api_client_handles_http_status_error():
    client = APIClient()
    mock_response = MagicMock()
    mock_response.status_code = 500

    with patch("httpx.Client") as MockClient:
        MockClient.return_value.__enter__ = lambda s: s
        MockClient.return_value.__exit__ = MagicMock(return_value=False)
        MockClient.return_value.get.side_effect = httpx.HTTPStatusError(
            "Server Error", request=MagicMock(), response=mock_response
        )
        res = client.fetch_analytics()
        assert res["error"] == "http_error"
        assert res["status"] == 500


def test_api_client_handles_unknown_error():
    client = APIClient()

    with patch("httpx.Client") as MockClient:
        MockClient.return_value.__enter__ = lambda s: s
        MockClient.return_value.__exit__ = MagicMock(return_value=False)
        MockClient.return_value.get.side_effect = RuntimeError("Something broke")
        res = client.fetch_analytics()
        assert res["error"] == "unknown_error"


def test_api_client_fetch_transactions_filters():
    client = APIClient()

    mock_response = MagicMock()
    mock_response.json.return_value = [{"id": 1}]

    with patch("httpx.Client") as MockClient:
        MockClient.return_value.__enter__ = lambda s: s
        MockClient.return_value.__exit__ = MagicMock(return_value=False)
        MockClient.return_value.get.return_value = mock_response
        client.fetch_transactions(risk_level="High", category="Electronics")
        MockClient.return_value.get.assert_called_once_with(
            f"{client.base_url}/transactions",
            params={"risk_level": "high", "category": "Electronics"},
        )


def test_api_client_fetch_transactions_no_filters():
    client = APIClient()

    mock_response = MagicMock()
    mock_response.json.return_value = [{"id": 1}]

    with patch("httpx.Client") as MockClient:
        MockClient.return_value.__enter__ = lambda s: s
        MockClient.return_value.__exit__ = MagicMock(return_value=False)
        MockClient.return_value.get.return_value = mock_response
        result = client.fetch_transactions(risk_level="All", category="All")
        MockClient.return_value.get.assert_called_once_with(
            f"{client.base_url}/transactions",
            params={},
        )
        assert result == [{"id": 1}]


def test_api_client_fetch_transactions_on_error_returns_empty():
    client = APIClient()

    with patch("httpx.Client") as MockClient:
        MockClient.return_value.__enter__ = lambda s: s
        MockClient.return_value.__exit__ = MagicMock(return_value=False)
        MockClient.return_value.get.side_effect = httpx.ConnectError("down")
        result = client.fetch_transactions()
        assert result == []


def test_api_client_fetch_deep_dive():
    client = APIClient()
    mock_response = MagicMock()
    mock_response.json.return_value = {"risk_assessment": "critical"}

    with patch("httpx.Client") as MockClient:
        MockClient.return_value.__enter__ = lambda s: s
        MockClient.return_value.__exit__ = MagicMock(return_value=False)
        MockClient.return_value.get.return_value = mock_response
        res = client.fetch_deep_dive(10)
        assert res["risk_assessment"] == "critical"


def test_api_client_trigger_synthesis():
    client = APIClient()
    mock_response = MagicMock()
    mock_response.json.return_value = {"status": "success"}

    with patch("httpx.Client") as MockClient:
        MockClient.return_value.__enter__ = lambda s: s
        MockClient.return_value.__exit__ = MagicMock(return_value=False)
        MockClient.return_value.post.return_value = mock_response
        res = client.trigger_synthesis()
        assert res["status"] == "success"


def test_api_client_trigger_synthesis_error():
    client = APIClient()

    with patch("httpx.Client") as MockClient:
        MockClient.return_value.__enter__ = lambda s: s
        MockClient.return_value.__exit__ = MagicMock(return_value=False)
        MockClient.return_value.post.side_effect = Exception("Timeout")
        res = client.trigger_synthesis()
        assert "error" in res
