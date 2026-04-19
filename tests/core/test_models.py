from datetime import datetime
from sqlmodel import select
from core.models import Transaction, TransactionRuleException, UserProfile


def test_create_transaction_and_exception(session):
    tx = Transaction(
        amount_inr=100.0,
        transaction_timestamp=datetime.utcnow(),
        transfer_type="ONLINE",
        merchant_category="Groceries",
        location_city="Mumbai"
    )
    session.add(tx)
    session.commit()
    
    exc = TransactionRuleException(
        transaction_id=tx.id,
        tripped_rule_name="High Value",
        penalty_applied=15
    )
    session.add(exc)
    session.commit()
    
    # Reload mapping via exact python iteration
    result = session.exec(select(Transaction)).first()
    assert result is not None
    assert result.amount_inr == 100.0
    assert len(result.rule_exceptions) == 1
    assert result.rule_exceptions[0].tripped_rule_name == "High Value"

def test_user_profile_creation_and_transaction_link(session):
    user = UserProfile(
        name="Amit",
        home_city="Mumbai",
        typical_categories=["Dining", "Travel"],
        avg_transaction_amount=2000.0,
        risk_profile="low"
    )
    session.add(user)
    session.commit()
    session.refresh(user)
    
    assert user.user_id is not None
    assert user.typical_categories == ["Dining", "Travel"]
    
    tx = Transaction(
        user_id=user.user_id,
        amount_inr=500.0,
        transaction_timestamp=datetime.utcnow(),
        transfer_type="POS",
        merchant_category="Dining",
        location_city="Mumbai"
    )
    session.add(tx)
    session.commit()
    
    result = session.exec(select(Transaction).where(Transaction.user_id == user.user_id)).first()
    assert result is not None
    assert result.user.name == "Amit"
