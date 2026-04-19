"""Tests for GET /transactions endpoint with filters."""


def test_list_all_transactions(seeded_client):
    """Should return all 5 seeded transactions."""
    response = seeded_client.get("/transactions")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 5


def test_transactions_have_risk_level(seeded_client):
    """Each transaction should include a derived risk_level field."""
    response = seeded_client.get("/transactions")
    data = response.json()
    for tx in data:
        assert "risk_level" in tx
        assert tx["risk_level"] in ("low", "medium", "high", "critical")


def test_filter_by_risk_level_low(seeded_client):
    """Filter for 'low' should return only score 0-25 transactions."""
    response = seeded_client.get("/transactions?risk_level=low")
    data = response.json()
    assert len(data) == 2  # score 0 and 20
    for tx in data:
        assert tx["computed_risk_score"] <= 25


def test_filter_by_risk_level_critical(seeded_client):
    """Filter for 'critical' should return only score 76-100 transactions."""
    response = seeded_client.get("/transactions?risk_level=critical")
    data = response.json()
    assert len(data) == 1
    assert data[0]["computed_risk_score"] == 95


def test_filter_by_category(seeded_client):
    """Filter by category should match case-insensitively."""
    response = seeded_client.get("/transactions?category=crypto")
    data = response.json()
    assert len(data) == 1
    assert data[0]["merchant_category"] == "Crypto"


def test_filter_no_results(seeded_client):
    """Filter for nonexistent category should return empty list."""
    response = seeded_client.get("/transactions?category=NonExistent")
    data = response.json()
    assert data == []


def test_empty_db_returns_empty_list(client):
    """With no data, transactions endpoint should return empty list."""
    response = client.get("/transactions")
    assert response.status_code == 200
    assert response.json() == []


def test_transactions_include_tripped_rules(seeded_client):
    """Critical transaction should include its tripped rules."""
    response = seeded_client.get("/transactions?risk_level=critical")
    data = response.json()
    assert len(data) == 1
    tx = data[0]
    assert len(tx["tripped_rules"]) == 4
    rule_names = [r["rule_name"] for r in tx["tripped_rules"]]
    assert "High Value" in rule_names
    assert "Geographic Anomaly" in rule_names
