"""Data synthesis endpoint (BR-API-002)."""

from fastapi import APIRouter
from api.schemas import GenerationResponse
from api.services.orchestrator import run_synthesis

router = APIRouter(tags=["Synthesis"])


@router.post("/synthesis/generate", response_model=GenerationResponse)
def generate_data():
    """Clear DB, generate 1000 transactions, evaluate all, persist."""
    return run_synthesis()
