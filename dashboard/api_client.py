"""HTTP Client mapping Streamlit frontend to FastAPI backend."""

import logging
import httpx
from typing import Dict, List, Any, Optional

log = logging.getLogger("fraudshield.dashboard.api")

BASE_URL = "http://localhost:8000"

class APIClient:
    def __init__(self, base_url: str = BASE_URL):
        self.base_url = base_url
        self.timeout = 10.0
        
    def _get(self, endpoint: str, params: Optional[Dict] = None, timeout: Optional[float] = None) -> Dict[str, Any]:
        """Base GET request with fallback handling."""
        try:
            with httpx.Client(timeout=timeout or self.timeout) as client:
                response = client.get(f"{self.base_url}{endpoint}", params=params)
                response.raise_for_status()
                return response.json()
        except httpx.ConnectError:
            log.error(f"Connection failed to {self.base_url}{endpoint}")
            return {"error": "connection_failed"}
        except httpx.HTTPStatusError as exc:
            log.error(f"HTTP error {exc.response.status_code} for {endpoint}")
            return {"error": "http_error", "status": exc.response.status_code}
        except Exception as exc:
            log.error(f"Unexpected error calling {endpoint}: {exc}")
            return {"error": "unknown_error"}

    def fetch_analytics(self) -> Dict[str, Any]:
        return self._get("/analytics/summary")
        
    def fetch_transactions(self, risk_level: str = None, category: str = None) -> List[Dict[str, Any]]:
        params = {}
        if risk_level and risk_level != "All":
            params["risk_level"] = risk_level.lower()
        if category and category != "All":
            params["category"] = category
            
        result = self._get("/transactions", params=params)
        if isinstance(result, dict) and "error" in result:
            return [] # Fail gracefully returning empty list
        return result

    def fetch_deep_dive(self, transaction_id: int) -> Dict[str, Any]:
        """Call AI backend endpoint over POST loosely coupled."""
        try:
            with httpx.Client(timeout=45.0) as client:
                response = client.post(
                    f"{self.base_url}/analyze-transaction",
                    json={"transaction_id": transaction_id}
                )
                response.raise_for_status()
                return response.json()
        except httpx.TimeoutException:
            log.error("AI Analysis timed out. Triggering fallback.")
            return {"error": "timeout", "message": "Backend AI generation timed out. Please rely on local heuristics."}
        except Exception as exc:
            log.error(f"AI Analysis failed: {exc}")
            return {"error": "failed", "message": "AI Analysis system is currently overloaded or unreachable. Please rely on local heuristics."}
        
    def trigger_synthesis(self) -> Dict[str, Any]:
        """Trigger global data regeneration via POST."""
        try:
            with httpx.Client(timeout=30.0) as client:
                response = client.post(f"{self.base_url}/synthesis/generate")
                response.raise_for_status()
                return response.json()
        except Exception as exc:
            log.error(f"Synthesis trigger failed: {exc}")
            return {"error": str(exc)}
