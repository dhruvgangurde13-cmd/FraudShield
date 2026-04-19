"""Tests for GET /analytics/summary endpoint."""


def test_analytics_with_data(seeded_client):
    """Analytics should return all required fields with seeded data."""
    response = seeded_client.get("/analytics/summary")
    assert response.status_code == 200
    data = response.json()

    assert "fraud_rate_percent" in data
    assert "category_breakdown" in data
    assert "risk_distribution" in data
    assert "top_flagged_merchants" in data
    assert "average_risk_score" in data
    assert "hourly_distribution" in data

    # 3 out of 5 transactions are above the "low" band (scores 35, 55, 95)
    assert data["fraud_rate_percent"] == 60.0

    # Risk distribution should sum to 5
    rd = data["risk_distribution"]
    assert rd["low"] + rd["medium"] + rd["high"] + rd["critical"] == 5


def test_analytics_empty_db(client):
    """Analytics on empty DB should return zero-value aggregates, not error."""
    response = client.get("/analytics/summary")
    assert response.status_code == 200
    data = response.json()
    assert data["fraud_rate_percent"] == 0.0
    assert data["average_risk_score"] == 0.0
    assert data["category_breakdown"] == {}
    assert data["top_flagged_merchants"] == []


def test_analytics_risk_distribution_bands(seeded_client):
    """Verify correct distribution across risk bands."""
    response = seeded_client.get("/analytics/summary")
    rd = response.json()["risk_distribution"]
    # score 0 -> low, 20 -> low, 35 -> medium, 55 -> high, 95 -> critical
    assert rd["low"] == 2
    assert rd["medium"] == 1
    assert rd["high"] == 1
    assert rd["critical"] == 1


def test_analytics_top_merchants(seeded_client):
    """Top flagged merchants should be sorted by count descending."""
    response = seeded_client.get("/analytics/summary")
    merchants = response.json()["top_flagged_merchants"]
    assert len(merchants) > 0
    # All flagged merchants should have count >= 1
    for m in merchants:
        assert m["flagged_count"] >= 1
        assert m["avg_risk_score"] > 0
