"""Health check endpoint (BR-API-001)."""

from fastapi import APIRouter

router = APIRouter(tags=["Health"])


@router.get("/health")
def health_check():
    """Liveness probe — no DB check required."""
    return {"status": "healthy"}
