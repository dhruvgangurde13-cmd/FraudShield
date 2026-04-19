# NFR Requirements Plan (Unit 1)

## Overview
We need to lock in the non-functional requirements targeting specifically Unit 1 (Core Engine & Data Synthesis). This includes testing rigor to achieve 90% TDD metrics and preventing memory issues under the strict 4GB Windows constraint.

Please answer the following NFR questions:

### Question 1: Code Quality & Typing Constraints
To achieve the 90% Pytest TDD requirement on the Core Logic securely, should we also mandate strict statically typed bounds?

A) **Pytest Only**: Just stick to standard Python testing.
B) **Strict Typing (MyPy)**: Enforce strict Python type hints and run a `mypy --strict` gate before evaluating test coverage.
X) Other (please describe after [Answer]: tag below)

[Answer]: A

### Question 2: Memory & Scaling Strategy
The requirement mandates operating safely below 4GB RAM. While the synthetic dataset is currently designed at 1,000 records, how should the synthesis insertion logic be built?

A) **In-Memory Lists**: Generate all 1,000 records into a native Python array in memory, then bulk insert to SQLite at once (Fastest, uses slightly more RAM but perfectly safe for 1k).
B) **Batch Yielding**: Synthesize and write in batches of 100 using generators (Slightly slower, but scales safely to 10M+ rows without an Out-Of-Memory fault).
X) Other (please describe after [Answer]: tag below)

[Answer]: A

### Question 3: Performance Check (Latency)
How fast must the OOP Rule Engine evaluate a single standalone transaction?

A) **Ultra-Fast (<2ms)**: Require heavy caching and stripped logic.
B) **Standard (<50ms)**: Typical Python execution time mapping over 5 classes.
X) Other (please describe after [Answer]: tag below)

[Answer]: B

## Generation Steps
These steps will execute post-approval:
- [ ] Incorporate NFR answers.
- [ ] Generate `guide-docs/build/unit-1/nfr-requirements/nfr-requirements.md` mapping memory limitations, test boundaries, and speed targets.
- [ ] Generate `guide-docs/build/unit-1/nfr-requirements/tech-stack-decisions.md` detailing the strict Python dependencies used (pytest, pytest-cov, sqlmodel) to achieve these Non-Functional Rules.
