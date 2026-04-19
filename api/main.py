"""FraudShield FastAPI application assembly.

CORS, middleware, router registration, and DB init on startup.
"""

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from api.middleware import RequestLoggingMiddleware
from api.routes import health, synthesis, transactions, analytics
from api.services.orchestrator import init_db
from api.config import config

# --- Logging setup ---
logging.basicConfig(
    level=logging.INFO,
    format="[%(asctime)s] %(message)s",
    datefmt="%Y-%m-%dT%H:%M:%S",
)
log = logging.getLogger("fraudshield")


# --- Lifespan ---
@asynccontextmanager
async def lifespan(app: FastAPI):
    """Startup: init DB and check API key."""
    init_db()
    if not config.gemini_api_key:
        log.warning("GEMINI_API_KEY not configured — deep-dive will use local fallback only")
    else:
        log.info(f"Gemini configured: primary={config.gemini_primary_model}, fallback={config.gemini_fallback_model}")
    yield


# --- App ---
app = FastAPI(
    title="FraudShield API",
    description="AI-powered fraud detection for Indian banking transactions",
    version="1.0.0",
    lifespan=lifespan,
)

# CORS — open for localhost dev (NFR-SEC-003)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request logging (NFR-LOG-001)
app.add_middleware(RequestLoggingMiddleware)

# Routers
app.include_router(health.router)
app.include_router(synthesis.router)
app.include_router(transactions.router)
app.include_router(analytics.router)
