# NFR Design Plan (Unit 1)

## Overview
We need to design the structural system patterns to satisfy our NFR boundaries (< 50ms latency, native Python tests natively scaling limits vs 4GB limits).

Please answer the following architectural questions regarding the Engine structure:

### Question 1: Performance Pattern (Rule Engine Pipeline)
The core rule engine target is <50ms. To achieve this, how should the Iterator Strategy Pattern execute its rules?

A) **Always Exhaustive**: Evaluate all 5 rules every time. The AI needs to see *every* broken rule flag logically for a deep dive, even if the score already maxed at 100 on the first 3 checks.
B) **Short-Circuiting (Fast-Fail)**: Stop evaluating rules the moment `Total Score == 100`. Returns <1ms, but the AI won't know if the remaining un-checked rules were also broken.
X) Other (please describe after [Answer]: tag below)

[Answer]: A

### Question 2: Logical Components (Data Connector Mocking)
For our TDD structure against `sqlite:///:memory:`, what pattern handles the connections cleanly inside the limits?

A) **Session Generator Dependency**: Expose a single isolated SQLAlchemy/SQLModel Session Maker generator cleanly managed by Pytest `yield` fixtures (prevents cross-test interference entirely).
B) **Global Singleton Connection**: A singleton mapped strictly across the entire application thread. (Faster, but tests might pollute each other without manual teardowns).
X) Other (please describe after [Answer]: tag below)

[Answer]: A

## Generation Steps
- [ ] Evaluate chosen design logic natively.
- [ ] Generate `guide-docs/build/unit-1/nfr-design/nfr-design-patterns.md` formalizing whether exhaustive algorithms or connection patterns act as bounds.
- [ ] Generate `guide-docs/build/unit-1/nfr-design/logical-components.md` generating component maps (Sessions, Memory Stores).
