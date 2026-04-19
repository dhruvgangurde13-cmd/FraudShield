from core.models import Transaction, TransactionRuleException

def evaluate_transaction(tx: Transaction) -> Transaction:
    """ Evaluates the transaction against statically hardcoded heuristics. """
    total_score = 0
    exceptions = []
    
    def log_exception(name: str, penalty: int):
        nonlocal total_score
        total_score += penalty
        exceptions.append(TransactionRuleException(tripped_rule_name=name, penalty_applied=penalty))

    # Extreme High Value (100)
    if tx.amount_inr > 200000.00 or (tx.user and tx.amount_inr > tx.user.avg_transaction_amount * 10):
        log_exception("Extreme High Value", 100)
        
    # High Value (35)
    if tx.amount_inr > 50000.00 or (tx.user and tx.amount_inr > tx.user.avg_transaction_amount * 3):
        log_exception("High Value", 35)
        
    # Velocity Check (30)
    if tx.terminal_id and tx.terminal_id.startswith('99'):
        log_exception("Velocity Check", 30)
        
    # Geographic Anomaly (25)
    if tx.location_city == "Unknown" or (tx.ip_address and tx.ip_address.startswith('10.')) or (tx.user and tx.user.home_city and tx.location_city != tx.user.home_city):
        log_exception("Geographic Anomaly", 25)
        
    # Category Mismatch (20)
    if tx.merchant_category == "Crypto" or (tx.user and tx.user.typical_categories and tx.merchant_category not in tx.user.typical_categories):
        log_exception("Category Mismatch", 20)
        
    # Unusual Hours (10)
    if 0 <= tx.transaction_timestamp.hour <= 5:
        log_exception("Unusual Hours", 10)
            
    tx.computed_risk_score = min(total_score, 100)
    
    if tx.computed_risk_score >= 80:
        tx.risk_level = "High"
    elif tx.computed_risk_score >= 40:
        tx.risk_level = "Medium"
    else:
        tx.risk_level = "Low"
        
    tx.rule_exceptions.extend(exceptions)
    return tx
