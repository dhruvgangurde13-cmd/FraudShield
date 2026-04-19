# Code Generation Plan (Unit 1: Core Engine)

## Context & Boundaries
- **Workspace Root**: `c:/Users/HP/Workspaces/FraudShield/`
- **Project Structure**: Multi-unit Monolith (`core/`, `api/`, `dashboard/`).
- **Unit Target**: `core/`
- **Assigned Stories**: 
  - Story 1: Synthesize Transaction Data
  - Story 2: Evaluate Transactions Against Rules Engine
- **Mapped NFRs**: Exhaustive Rule Iteration, <50ms checks, Pytest Session Generator fixtures, SQLModel tracking bounds.

## Generation Sequence Steps

### Step 1: Base Environment Mapping
- [x] Create workspace root `requirements.txt` containing dependencies (`sqlmodel`, `pytest`, `pytest-cov`, `Faker`).
- [x] Initialize standard Python package space (`core/__init__.py`).
- [x] Setup `pytest.ini` limiting 90% trace metrics natively isolating `tests/`.

### Step 2: Domain Schema Layer (Data/Rules)
- [x] Create `core/models.py` defining the `Transaction` entity with `SQLModel` fields (including nullable constraints for Mixed Types).
- [x] Create `core/models.py` rule boundary tables (e.g., `TransactionRuleException`).

### Step 3: Domain Schema Testing 
- [x] Create `tests/conftest.py` with the Memory SQLite `session` dependency generator fixture.
- [x] Create `tests/core/test_models.py` verifying SQLModel writes accurately track schemas.

### Step 4: Data Synthesis Utility
- [x] Create `core/synthesizer.py` implementing `generate_transactions()` leveraging `Faker` to dump 1k specific rows mapping geographic, value, and categorical bounds to trigger constraints natively.

### Step 5: Data Synthesis Testing
- [x] Create `tests/core/test_synthesizer.py` asserting length == 1000, and bounds constraints mapping cleanly into the Test Session.

### Step 6: OOP Rule Engine
- [x] Create `core/rules.py` subclassing `BaseRule` into the 5 explicit strategy validators (Geo +35, Velocity +25, etc.). 
- [x] Create `core/engine.py` connecting the exhaustive iterator strategy attaching accumulated penalties cleanly into `Transaction` objects.

### Step 7: Engine Testing & Coverage Check
- [x] Create `tests/core/test_engine.py` verifying combinations of transaction bounds return correct sums up to exactly 100 max.

### Step 8: Finalization
- [x] Update documentation artifacts.
- [x] Finalize Unit 1 tracking.
