from datetime import datetime
from core.models import Transaction, UserProfile
from core.engine import evaluate_transaction

def test_high_value_unusual_hours():
    tx = Transaction(
        amount_inr=60000.0, # High Value +15
        transaction_timestamp=datetime(2023, 1, 1, 3, 30), # Unusual +20
        transfer_type="ONLINE",
        merchant_category="Dining",
        location_city="Mumbai"
    )
    evaluated_tx = evaluate_transaction(tx)
    
    assert evaluated_tx.computed_risk_score == 45 # High Value (35) + Unusual (10)
    assert evaluated_tx.risk_level == "Medium"
    names = [e.tripped_rule_name for e in evaluated_tx.rule_exceptions]
    assert "High Value" in names
    assert "Unusual Hours" in names
    assert len(names) == 2

def test_category_crypto():
    tx = Transaction(
        amount_inr=100.0,
        transaction_timestamp=datetime(2023, 1, 1, 12, 30),
        transfer_type="ONLINE",
        merchant_category="Crypto", # Crypto limit -> 5 pts
        location_city="Mumbai"
    )
    evaluated_tx = evaluate_transaction(tx)
    assert evaluated_tx.computed_risk_score == 20 # Category Mismatch (20)
    assert evaluated_tx.risk_level == "Low"
    assert evaluated_tx.rule_exceptions[0].tripped_rule_name == "Category Mismatch"
    
def test_all_rules_trigger_cap_max_100():
    tx = Transaction(
        amount_inr=100000.0, # High Value +15
        transaction_timestamp=datetime(2023, 1, 1, 1, 30), # Unusual +20
        transfer_type="POS",
        merchant_category="Crypto", # Category +5
        location_city="Unknown", # Geo +35
        terminal_id="99ABC" # Velocity +25
    )
    # Total natively evaluates exactly 100 bound constraints natively
    evaluated_tx = evaluate_transaction(tx)
    assert evaluated_tx.computed_risk_score == 100
    assert evaluated_tx.risk_level == "High"
    assert len(evaluated_tx.rule_exceptions) == 5

def test_extreme_high_value_anomaly():
    tx = Transaction(
        amount_inr=300000.0,
        transaction_timestamp=datetime(2023, 1, 1, 14, 30),
        transfer_type="ONLINE",
        merchant_category="Jewelry",
        location_city="Mumbai"
    )
    evaluated_tx = evaluate_transaction(tx)
    assert evaluated_tx.computed_risk_score == 100 # Capped at 100 natively
    assert evaluated_tx.risk_level == "High"
    names = [e.tripped_rule_name for e in evaluated_tx.rule_exceptions]
    assert "Extreme High Value" in names

def test_user_profile_triggers_category():
    user = UserProfile(name="Ravi", home_city="Delhi", typical_categories=["Groceries"], avg_transaction_amount=1000.0, risk_profile="low")
    tx = Transaction(
        amount_inr=500.0,
        transaction_timestamp=datetime(2023, 1, 1, 14, 30),
        transfer_type="POS",
        merchant_category="Electronics", # Not in user categories
        location_city="Delhi", # Matches user city
        user=user
    )
    evaluated_tx = evaluate_transaction(tx)
    names = [e.tripped_rule_name for e in evaluated_tx.rule_exceptions]
    assert "Category Mismatch" in names

def test_user_profile_triggers_geo_anomaly():
    user = UserProfile(name="Priya", home_city="Mumbai", typical_categories=["Travel"], avg_transaction_amount=5000.0, risk_profile="low")
    tx = Transaction(
        amount_inr=1000.0,
        transaction_timestamp=datetime(2023, 1, 1, 14, 30),
        transfer_type="POS",
        merchant_category="Travel",
        location_city="Pune", # Mismatch city
        user=user
    )
    evaluated_tx = evaluate_transaction(tx)
    names = [e.tripped_rule_name for e in evaluated_tx.rule_exceptions]
    assert "Geographic Anomaly" in names

def test_user_profile_triggers_high_value():
    user = UserProfile(name="Raj", home_city="Bengaluru", typical_categories=["Dining"], avg_transaction_amount=1000.0, risk_profile="low")
    tx = Transaction(
        amount_inr=3500.0, # > 3 * 1000.0
        transaction_timestamp=datetime(2023, 1, 1, 14, 30),
        transfer_type="POS",
        merchant_category="Dining",
        location_city="Bengaluru",
        user=user
    )
    evaluated_tx = evaluate_transaction(tx)
    names = [e.tripped_rule_name for e in evaluated_tx.rule_exceptions]
    assert "High Value" in names
