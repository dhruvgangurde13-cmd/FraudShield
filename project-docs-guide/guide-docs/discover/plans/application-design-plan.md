# Application Design Plan

## Design Approach & Choices
To properly map out the responsibilities of the FastAPI Backend, Streamlit Frontend, and core Rule Engine, we need to clarify a few architectural implementation details. 

Please answer the following questions to guide the detailed component designs:

### Question 1
For the core Rule Engine, how should individual fraud rules (like Velocity Check, High Value) be structured?

A) Functional approach: Simple standalone functions that return boolean flags.
B) Object-Oriented Strategy Pattern: Base `Rule` class with subclasses for each rule, allowing dynamic configuration extensions.
C) Hardcoded monolithic evaluation function for maximum speed.
X) Other (please describe after [Answer]: tag below)

[Answer]: B

### Question 2
For data modeling and SQLite interaction, what ORM or data layer approach is preferred?

A) SQLAlchemy ORM paired with Pydantic for validation.
B) Raw SQLite queries (via standard `sqlite3` driver) for absolute minimal dependencies and maximum control.
C) SQLModel (which combines Pydantic and SQLAlchemy natively).
X) Other (please describe after [Answer]: tag below)

[Answer]: C

## Artifact Generation Steps (Post-Approval)
- [ ] Generate `components.md` with component definitions and high-level responsibilities.
- [ ] Generate `component-methods.md` with method signatures (business rules detailed later).
- [ ] Generate `services.md` with service definitions and orchestration patterns.
- [ ] Generate `component-dependency.md` with dependency relationships, data flow diagrams, and communication patterns.
- [ ] Validate design completeness and consistency across all artifacts.
