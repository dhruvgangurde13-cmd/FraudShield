# Unit of Work Plan

## Overview
We need to divide the Application Design generated into distinct "Units" that we can iteratively build out and test (in sequence or parallel).

Please answer the following questions to establish our Unit boundaries and Code Organization strategy, given this is a Greenfield project.

### Question 1: Code Organization
How should the root codebase directory space be structured to house the FastAPI backend and Streamlit dashboard?

A) **Monorepo Flat Structure**: Unified Python environment handling everything under the root folder with sub-packages like `./api/`, `./dashboard/`, and `./core/`.
B) **Isolated Sub-projects**: Distinct folders like `./backend/` and `./frontend/` holding entirely separated dependency files (i.e. separate `requirements.txt`/envs).
C) **Single Package**: Everything inside one package `./fraudshield` with entrypoint scripts doing both.
X) Other (please describe after [Answer]: tag below)

[Answer]: A

### Question 2: Development Sequence
Given the 90% TDD requirement and testing constraints, how should the development of these units be heavily prioritized?

A) **Bottom-Up**: Build Data Synthesizer & Rule Engine first. Then FastAPI wrapper. Then Streamlit Dashboard.
B) **API-First**: Build the FastAPI interface with mocked logic, bind it to Streamlit, then backfill the Rule Engine.
X) Other (please describe after [Answer]: tag below)

[Answer]: A

## Unit Artifacts Action Items
These steps will be executed securely once the above answers define the boundaries:
- [ ] Generate `guide-docs/discover/application-design/unit-of-work.md` with unit definitions and responsibilities, mapping to the determined codebase structure.
- [ ] Generate `guide-docs/discover/application-design/unit-of-work-dependency.md` with dependency matrix mapping out execution priority.
- [ ] Generate `guide-docs/discover/application-design/unit-of-work-story-map.md` attaching exactly which User Stories from Phase 1 mapped to which technical Unit.
- [ ] Validate unit boundaries and dependencies.
- [ ] Ensure all stories are assigned to completely testable units.
