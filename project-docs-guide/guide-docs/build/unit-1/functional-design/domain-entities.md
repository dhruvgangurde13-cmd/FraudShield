# Domain Entities (Unit 1)

## Entity Relationship Map
```mermaid
classDiagram
    class Transaction {
        +Integer id
        +Float amount_inr
        +String transaction_timestamp
        +String transfer_type (ONLINE vs POS)
        +String merchant_category
        +String merchant_code (Nullable)
        +String terminal_id (Nullable)
        +String ip_address (Nullable)
        +String location_city
        +Integer computed_risk_score
    }
    
    class TransactionRuleException {
        +Integer id
        +Integer transaction_id
        +String tripped_rule_name
        +Integer penalty_applied
    }
    
    Transaction "1" -- "*" TransactionRuleException: Generates >
```

## SQLModel Field Contracts (Mixed Entity)
Following the structural mapping to handle dual logic nodes across **Mixed Types** covering Point-of-Sale physical items alongside heavy Online transactions, the core Entity will leverage nullable optional markers correctly without breaking native indexing logic inside SQLite mappings.

- `amount_inr`: Enforced Float tracking direct valuation ranges natively.
- `transfer_type`: String Enum bounds enforcing `['POS', 'ONLINE']`.
- `ip_address`: If target is mapped purely `ONLINE`, this tracking feature allows Anomaly bounds to detect spoofing or routing loops safely. Nullable.
- `merchant_code` / `terminal_id`: If mapping represents physical `POS`, these identifiers track velocity spikes locally. Nullable.
