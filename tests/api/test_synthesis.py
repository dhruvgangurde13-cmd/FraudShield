"""Tests for POST /synthesis/generate endpoint."""

from unittest.mock import patch


def test_synthesis_returns_success(client):
    """Synthesis should generate 1000 transactions and return metadata."""
    response = client.post("/synthesis/generate")
    assert response.status_code == 200
    data = response.json()
    assert data["total_generated"] == 1000
    assert data["status"] == "success"
    assert "timestamp" in data
    assert isinstance(data["total_flagged"], int)
    assert data["total_flagged"] >= 0


def test_synthesis_creates_transactions(client):
    """After synthesis, GET /transactions should return 1000 records."""
    client.post("/synthesis/generate")
    response = client.get("/transactions")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1000


def test_synthesis_full_reset(client):
    """Running synthesis twice should still yield exactly 1000 records (full reset)."""
    client.post("/synthesis/generate")
    client.post("/synthesis/generate")
    response = client.get("/transactions")
    assert response.status_code == 200
    assert len(response.json()) == 1000
