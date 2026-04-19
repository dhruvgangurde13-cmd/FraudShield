# NFR Design Patterns (Unit 1)

## Exhaustive Evaluation Strategy
To fulfill the latency demands (< 50ms) without compromising logic completeness for Gemini AI integration, the engine will NOT short-circuit early.

**Pattern Used**: Iterative Pipeline Processing
**Mechanics**: The BaseRule evaluator iterates cleanly over all dynamically loaded module instances. Risk properties and `tripped_rule_name` properties append to native arrays mapping the output string. The speed impact is incredibly negligible due to native Python iteration performance bounds, yet guarantees the backend endpoints receive exactly every broken limit attached uniquely per transaction.

## Pytest Dependency Injection Bounds
Testing bounds heavily mandate preventing "SQL Leakage" between isolated test runs, especially ensuring 90% TDD execution remains flawless and deterministic across `sqlite:///:memory:`.

**Pattern Used**: Explicit Session Yielding (Generator FIxtures)
**Mechanics**: Connection engines act globally merely to define the schema syntax. However, testing hooks override standard connections leveraging Pytest `@pytest.fixture()` functions utilizing `yield session`. Standard fast-fail transaction rollbacks occur immediately post-yield protecting total isolation limits safely.
