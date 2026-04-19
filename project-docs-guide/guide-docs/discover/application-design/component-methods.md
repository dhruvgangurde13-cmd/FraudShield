# Component Methods

## Mermaid Class Diagram

```mermaid
classDiagram
    class BaseRule {
        <<interface>>
        +name: str
        +penalty_score: int
        +evaluate(transaction: TransactionModel) bool
    }
    class HighValueRule {
        +evaluate(transaction) bool
    }
    class GeographicRule {
         +evaluate(transaction) bool
    }
    class TimeAnomalyRule {
         +evaluate(transaction) bool
    }
    BaseRule <|-- HighValueRule
    BaseRule <|-- GeographicRule
    BaseRule <|-- TimeAnomalyRule

    class DataRepository {
        +init_db() void
        +get_all_transactions() List~TransactionModel~
        +save_transactions(txs: List~TransactionModel~) void
        +get_transaction_by_id(id: int) TransactionModel
    }

    class GeminiService {
        +generate_fraud_explanation(tx: TransactionModel, broken_rules: List~str~) str
    }
```

## Method Signatures

### `DataRepository`
- `setup_database() -> None`: Generates SQLite file structure on boot if not existing.
- `bulk_insert_transactions(transactions: list[TransactionModel]) -> None`: Performs fast SQL writes for synthesis logic.
- `fetch_transactions(limit: int = 1000) -> list[TransactionModel]`: Returns evaluation arrays.

### `DataSynthesizer`
- `generate_transactions(count: int = 1000) -> list[TransactionModel]`: Creates mathematical mocks across Rupee currency parameters.

### `RuleEngine`
- `evaluate_transaction(tx: TransactionModel) -> TransactionAssessment`: Executes the sum rules iteration over all registered `BaseRule` implementations returning a computed class metadata structure holding the specific matched rules and risk integer.

### `GeminiService`
- `request_deep_dive(metadata_context: dict) -> DeepDiveAnalysisResponse`: Makes actual API ping to remote cluster utilizing predefined internal structured prompt engineering guidelines matching typical BFSI needs.

### `FastAPI Router`
- `GET /health` : Simple node status.
- `POST /synthesis/generate` : Triggers database flush and replacement records.
- `GET /transactions` : Receives dataset bounds.
- `GET /transactions/{id}/deepdive` : Activates Gemini node sequence.
