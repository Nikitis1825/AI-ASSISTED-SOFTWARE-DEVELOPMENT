# ADR-001: Prioritization architecture

Status: Accepted. Date: 2026-12-26.

## Context and options
Option A keeps validation, optimization, and formatting in one function/module. It minimizes files and is quick to change, but mixes trust-boundary checks with algorithm and presentation, making each harder to verify independently.

Option B separates validation/normalization, optimizer, and reporter adapter. Criteria: clear trust boundary, deterministic behavior, testability, low integration risk, and resource safety. Option B scores better on the first four and supports capacity capped to total costs. The current implementation expresses these as separate public adapter/optimizer functions and a validation block in `src/assessment.py`, preserving the PA1 entry point.

## Decision and consequences
Choose Option B. `prioritize_actions` remains backward compatible. `prioritize_actions_report` provides the four-field reporting contract; `prioritization_markdown` formats it. Accepted limitation: adapter is not called by `src/main.py` because the current JSON schema and CLI have no action budget or candidate-action input. Integration requires an explicit product input contract change.
