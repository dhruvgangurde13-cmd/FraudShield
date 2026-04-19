# Unit Test Execution

## Run Unit Tests

### 1. Execute All Unit Tests (Unit 1)
```powershell
pytest --cov=core --cov-report=term-missing --cov-fail-under=90 tests/
```

### 2. Review Test Results
- **Expected**: 3 Test Suites passing organically, 0 failures. (Models, Synthesizer, Engine).
- **Test Coverage**: Tracks explicitly mapping against `core/rules.py`, `core/synthesizer.py`, and `core/engine.py`. Minimum 90% expected.

### 3. Troubleshooting
- If Pytest throws `ModuleNotFoundError`, ensuring `$ENV:PYTHONPATH` spans the root `FraudShield/` directory.
- If memory triggers limits (above 4GB), ensure Pytest uses isolated `sqlite:///:memory:` fixtures natively in `conftest.py`.
