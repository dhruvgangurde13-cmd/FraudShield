"""Orchestrator service coordinating core engine, DB, and AI layers."""

import logging
from datetime import datetime

from sqlmodel import Session, SQLModel, create_engine, select, col

from core.models import Transaction, TransactionRuleException
from core.synthesizer import generate_transactions
from core.engine import evaluate_transaction
from api.config import config
from api.schemas import (
    TransactionResponse,
    RuleExceptionResponse,
    GenerationResponse,
    AnalyticsSummaryResponse,
    RiskDistribution,
    MerchantFlag,
    DeepDiveResponse,
    derive_risk_level,
)
from api.ai_service import execute_deep_dive

log = logging.getLogger("fraudshield.orchestrator")

# --- Database setup ---

engine = create_engine(config.database_url, echo=False)


def init_db() -> None:
    """Create all tables if they don't exist (BR-DATA-001)."""
    SQLModel.metadata.create_all(engine)


def get_session() -> Session:
    """Return a new database session."""
    return Session(engine)


# --- Flow 1: Synthesis pipeline (BR-API-002) ---

def run_synthesis() -> GenerationResponse:
    """Clear DB, generate 1000 txns, evaluate all, persist atomically."""
    with Session(engine) as session:
        # Step 1: Full reset
        session.exec(select(TransactionRuleException)).all()  # load for cascade awareness
        for tre in session.exec(select(TransactionRuleException)).all():
            session.delete(tre)
        for tx in session.exec(select(Transaction)).all():
            session.delete(tx)
        session.commit()

        # Step 2: Generate
        transactions = generate_transactions(count=1000)

        # Step 3 & 4: Evaluate and persist
        flagged_count = 0
        for tx in transactions:
            evaluate_transaction(tx)
            if tx.computed_risk_score > 0:
                flagged_count += 1
            session.add(tx)

        session.commit()

        log.info(f"synthesis_complete generated=1000 flagged={flagged_count}")
        return GenerationResponse(
            total_generated=1000,
            total_flagged=flagged_count,
            timestamp=datetime.now().isoformat(),
            status="success",
        )


# --- Flow 2: Transaction retrieval with filtering (BR-API-003) ---

def _build_transaction_response(tx: Transaction) -> TransactionResponse:
    """Convert a DB Transaction to an API response model."""
    return TransactionResponse(
        id=tx.id,
        amount_inr=tx.amount_inr,
        transaction_timestamp=tx.transaction_timestamp.isoformat(),
        transfer_type=tx.transfer_type,
        merchant_category=tx.merchant_category,
        merchant_code=tx.merchant_code,
        terminal_id=tx.terminal_id,
        ip_address=tx.ip_address,
        location_city=tx.location_city,
        computed_risk_score=tx.computed_risk_score,
        risk_level=derive_risk_level(tx.computed_risk_score),
        tripped_rules=[
            RuleExceptionResponse(
                rule_name=exc.tripped_rule_name,
                penalty_applied=exc.penalty_applied,
            )
            for exc in tx.rule_exceptions
        ],
    )


def fetch_transactions(
    risk_level: str | None = None,
    date_from: str | None = None,
    date_to: str | None = None,
    category: str | None = None,
) -> list[TransactionResponse]:
    """Retrieve transactions with optional filters (BR-FILTER-001 to 004)."""
    with Session(engine) as session:
        statement = select(Transaction)

        if category:
            statement = statement.where(
                col(Transaction.merchant_category).ilike(category)
            )

        if date_from:
            statement = statement.where(
                col(Transaction.transaction_timestamp) >= datetime.fromisoformat(date_from)
            )

        if date_to:
            statement = statement.where(
                col(Transaction.transaction_timestamp) <= datetime.fromisoformat(date_to)
            )

        transactions = session.exec(statement).all()

        # Apply risk_level filter in Python (score ranges from BR-RISK-001)
        if risk_level:
            level = risk_level.lower()
            score_ranges = {
                "low": (0, 25),
                "medium": (26, 50),
                "high": (51, 75),
                "critical": (76, 100),
            }
            if level in score_ranges:
                lo, hi = score_ranges[level]
                transactions = [
                    tx for tx in transactions
                    if lo <= tx.computed_risk_score <= hi
                ]

        return [_build_transaction_response(tx) for tx in transactions]


# --- Flow 3: Analytics aggregation (BR-API-004) ---

def compute_analytics() -> AnalyticsSummaryResponse:
    """Compute all analytics on-the-fly from SQLite (no caching)."""
    with Session(engine) as session:
        transactions = session.exec(select(Transaction)).all()

        total = len(transactions)
        if total == 0:
            return AnalyticsSummaryResponse(
                fraud_rate_percent=0.0,
                category_breakdown={},
                risk_distribution=RiskDistribution(),
                top_flagged_merchants=[],
                average_risk_score=0.0,
                hourly_distribution={},
            )

        # "Flagged" = anything above the "low" risk band (medium/high/critical).
        # This keeps fraud_rate, category_breakdown, top_flagged_merchants, and
        # hourly_distribution consistent with the Risk Distribution donut.
        flagged = [
            tx for tx in transactions
            if derive_risk_level(tx.computed_risk_score) != "low"
        ]
        fraud_rate = (len(flagged) / total) * 100

        # Category breakdown
        cat_breakdown: dict[str, int] = {}
        for tx in flagged:
            cat_breakdown[tx.merchant_category] = cat_breakdown.get(tx.merchant_category, 0) + 1

        # Risk distribution
        risk_dist = RiskDistribution()
        for tx in transactions:
            level = derive_risk_level(tx.computed_risk_score)
            setattr(risk_dist, level, getattr(risk_dist, level) + 1)

        # Top flagged merchants
        merchant_stats: dict[str, dict] = {}
        for tx in flagged:
            cat = tx.merchant_category
            if cat not in merchant_stats:
                merchant_stats[cat] = {"count": 0, "total_score": 0}
            merchant_stats[cat]["count"] += 1
            merchant_stats[cat]["total_score"] += tx.computed_risk_score

        top_merchants = sorted(merchant_stats.items(), key=lambda x: x[1]["count"], reverse=True)[:10]
        top_flagged = [
            MerchantFlag(
                merchant_category=cat,
                flagged_count=stats["count"],
                avg_risk_score=round(stats["total_score"] / stats["count"], 2),
            )
            for cat, stats in top_merchants
        ]

        # Average risk score across the full transaction population (0-100).
        avg_score = round(sum(tx.computed_risk_score for tx in transactions) / total, 2)

        # Hourly distribution (flagged only)
        hourly: dict[int, int] = {}
        for tx in flagged:
            h = tx.transaction_timestamp.hour
            hourly[h] = hourly.get(h, 0) + 1

        return AnalyticsSummaryResponse(
            fraud_rate_percent=round(fraud_rate, 2),
            category_breakdown=cat_breakdown,
            risk_distribution=risk_dist,
            top_flagged_merchants=top_flagged,
            average_risk_score=avg_score,
            hourly_distribution=hourly,
        )


# --- Flow 4: Deep-dive investigation (BR-API-005) ---

async def request_investigation(transaction_id: int) -> DeepDiveResponse | None:
    """Fetch transaction and run AI deep-dive with failover."""
    with Session(engine) as session:
        tx = session.get(Transaction, transaction_id)
        if tx is None:
            return None

        # Eagerly load rule exceptions before session closes
        rule_exceptions = list(tx.rule_exceptions)

        return await execute_deep_dive(tx, rule_exceptions)
