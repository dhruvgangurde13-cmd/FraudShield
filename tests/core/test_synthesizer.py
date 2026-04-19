from core.synthesizer import generate_transactions, generate_users

from sqlmodel import Session

def test_generate_transactions_length():
    txs = generate_transactions(count=150)
    assert len(txs) == 150

def test_generate_transactions_fields():
    txs = generate_transactions(count=10)
    for tx in txs:
        assert tx.amount_inr > 0
        assert tx.transfer_type in ['POS', 'ONLINE']
        if tx.transfer_type == 'ONLINE':
            assert tx.ip_address is not None
        else:
            assert tx.merchant_code is not None

def test_generate_users_length():
    users = generate_users(count=10)
    assert len(users) == 10
    
def test_generate_users_fields():
    users = generate_users(count=5)
    for u in users:
        assert u.name
        assert u.home_city in ["Mumbai", "Delhi", "Bangalore", "Pune", "Chennai"]
        assert len(u.typical_categories) >= 2
        assert u.avg_transaction_amount > 0
        assert u.risk_profile in ["low", "medium", "high"]

def test_generate_transactions_with_users():
    users = generate_users(count=5)
    txs = generate_transactions(count=20, users=users)
    assert len(txs) == 20
    # Ensure some are linked
    linked_txs = [t for t in txs if t.user is not None]
    assert len(linked_txs) > 0 # Statistically very high

def test_db_insert(session: Session):
    users = generate_users(count=10)
    session.add_all(users)
    session.commit()
    
    txs = generate_transactions(count=100, users=users)
    session.add_all(txs)
    session.commit()
    
    assert len(txs) == 100
    assert txs[0].id is not None
    assert users[0].user_id is not None
