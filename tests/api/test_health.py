"""Tests for GET /health endpoint."""


def test_health_returns_200(client):
    """Health check should always return 200 with status healthy."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}
