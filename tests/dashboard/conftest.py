"""Dashboard test fixtures."""

import pytest
from unittest.mock import MagicMock

@pytest.fixture
def mock_httpx_client():
    """Mock HTTP client for the API Client."""
    mock = MagicMock()
    return mock

@pytest.fixture
def sample_analytics():
    """Sample analytics response envelope."""
    return {
        "fraud_rate_percent": 15.5,
        "category_breakdown": {"Electronics": 10},
        "risk_distribution": {"low": 80, "medium": 5, "high": 10, "critical": 5},
        "top_flagged_merchants": [{"merchant_category": "Electronics", "flagged_count": 5, "avg_risk_score": 85.0}],
        "average_risk_score": 12.0,
        "hourly_distribution": {"1": 5, "2": 10}
    }
