"""Analytics summary endpoint (BR-API-004)."""

from fastapi import APIRouter
from api.schemas import AnalyticsSummaryResponse
from api.services.orchestrator import compute_analytics

router = APIRouter(tags=["Analytics"])


@router.get("/analytics/summary", response_model=AnalyticsSummaryResponse)
def analytics_summary():
    """Compute all fraud analytics on-the-fly (no caching)."""
    return compute_analytics()
