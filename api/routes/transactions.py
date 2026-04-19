"""Transaction listing and deep-dive endpoints (BR-API-003, BR-API-005)."""

from fastapi import APIRouter, HTTPException, Query
from api.schemas import TransactionResponse, DeepDiveResponse, AnalyzeTransactionRequest
from api.services.orchestrator import fetch_transactions, request_investigation

router = APIRouter(tags=["Transactions"])


@router.get("/transactions", response_model=list[TransactionResponse])
def list_transactions(
    risk_level: str | None = Query(None, description="Filter: low, medium, high, critical"),
    date_from: str | None = Query(None, description="Filter: ISO 8601 start date"),
    date_to: str | None = Query(None, description="Filter: ISO 8601 end date"),
    category: str | None = Query(None, description="Filter: merchant category name"),
):
    """Retrieve all transactions with optional filters (no pagination)."""
    return fetch_transactions(
        risk_level=risk_level,
        date_from=date_from,
        date_to=date_to,
        category=category,
    )


@router.post("/analyze-transaction", response_model=DeepDiveResponse)
async def analyze_transaction(req: AnalyzeTransactionRequest):
    """AI-powered analysis endpoint loosely coupled for Gemini."""
    result = await request_investigation(req.transaction_id)
    if result is None:
        raise HTTPException(status_code=404, detail=f"Transaction {req.transaction_id} not found")
    return result
