"""Shared test fixtures for Unit 2 API tests.

- In-memory SQLite for isolation (NFR-TEST-004)
- FastAPI TestClient (NFR-TEST-003)
- Sample transaction data
"""

import pytest
from unittest.mock import patch
from datetime import datetime

from sqlmodel import SQLModel, Session, create_engine
from sqlalchemy.pool import StaticPool
from fastapi.testclient import TestClient

from core.models import Transaction, TransactionRuleException


@pytest.fixture(name="test_engine")
def fixture_test_engine():
    """Create in-memory SQLite engine for test isolation."""
    engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
        echo=False
    )
    SQLModel.metadata.create_all(engine)
    return engine


@pytest.fixture(name="test_session")
def fixture_test_session(test_engine):
    """Provide a fresh DB session per test."""
    with Session(test_engine) as session:
        yield session


@pytest.fixture(name="client")
def fixture_client(test_engine):
    """FastAPI TestClient wired to in-memory DB."""
    with patch("api.services.orchestrator.engine", test_engine):
        with patch("api.services.orchestrator.init_db") as mock_init:
            mock_init.return_value = None
            from api.main import app
            with TestClient(app) as c:
                yield c


@pytest.fixture(name="sample_transaction")
def fixture_sample_transaction():
    """A single sample transaction for unit tests."""
    return Transaction(
        id=1,
        amount_inr=75000.00,
        transaction_timestamp=datetime(2026, 4, 8, 2, 30),
        transfer_type="POS",
        merchant_category="Electronics",
        merchant_code="MERCH01",
        terminal_id="99TRM",
        ip_address=None,
        location_city="Mumbai",
        computed_risk_score=60,
    )


@pytest.fixture(name="sample_rule_exceptions")
def fixture_sample_rule_exceptions():
    """Rule exceptions for the sample transaction."""
    return [
        TransactionRuleException(
            id=1,
            transaction_id=1,
            tripped_rule_name="High Value",
            penalty_applied=15,
        ),
        TransactionRuleException(
            id=2,
            transaction_id=1,
            tripped_rule_name="Unusual Hours",
            penalty_applied=20,
        ),
        TransactionRuleException(
            id=3,
            transaction_id=1,
            tripped_rule_name="Velocity Check",
            penalty_applied=25,
        ),
    ]


@pytest.fixture(name="seeded_client")
def fixture_seeded_client(test_engine):
    """TestClient with pre-seeded data (5 transactions, varying risk)."""
    # Seed data
    SQLModel.metadata.create_all(test_engine)
    with Session(test_engine) as session:
        txns = [
            Transaction(
                amount_inr=1000.00,
                transaction_timestamp=datetime(2026, 4, 8, 10, 0),
                transfer_type="ONLINE",
                merchant_category="Groceries",
                location_city="Delhi",
                ip_address="192.168.1.1",
                computed_risk_score=0,
            ),
            Transaction(
                amount_inr=30000.00,
                transaction_timestamp=datetime(2026, 4, 8, 3, 0),
                transfer_type="POS",
                merchant_category="Electronics",
                merchant_code="MC01",
                terminal_id="T001",
                location_city="Mumbai",
                computed_risk_score=20,
            ),
            Transaction(
                amount_inr=55000.00,
                transaction_timestamp=datetime(2026, 4, 8, 14, 0),
                transfer_type="ONLINE",
                merchant_category="Crypto",
                location_city="Bangalore",
                ip_address="10.0.0.1",
                computed_risk_score=55,
            ),
            Transaction(
                amount_inr=120000.00,
                transaction_timestamp=datetime(2026, 4, 8, 1, 30),
                transfer_type="POS",
                merchant_category="Travel",
                merchant_code="MC02",
                terminal_id="99ABC",
                location_city="Unknown",
                computed_risk_score=95,
            ),
            Transaction(
                amount_inr=5000.00,
                transaction_timestamp=datetime(2026, 4, 8, 12, 0),
                transfer_type="ONLINE",
                merchant_category="Dining",
                location_city="Chennai",
                ip_address="172.16.0.1",
                computed_risk_score=35,
            ),
        ]
        # Add rule exceptions for high-risk tx
        for tx in txns:
            session.add(tx)
        session.commit()

        # Add rule exceptions for the critical tx (id=4)
        session.add(TransactionRuleException(transaction_id=4, tripped_rule_name="High Value", penalty_applied=15))
        session.add(TransactionRuleException(transaction_id=4, tripped_rule_name="Unusual Hours", penalty_applied=20))
        session.add(TransactionRuleException(transaction_id=4, tripped_rule_name="Velocity Check", penalty_applied=25))
        session.add(TransactionRuleException(transaction_id=4, tripped_rule_name="Geographic Anomaly", penalty_applied=35))
        session.commit()

    with patch("api.services.orchestrator.engine", test_engine):
        with patch("api.services.orchestrator.init_db") as mock_init:
            mock_init.return_value = None
            from api.main import app
            with TestClient(app) as c:
                yield c
