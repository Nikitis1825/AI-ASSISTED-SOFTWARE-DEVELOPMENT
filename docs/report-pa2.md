# PA2 Report Draft: Risk Action Prioritization

## 1. Introduction and research context
This work continues the educational personal-data risk assessment prototype documented in `outputs/PROJECT_SPEC.md`. PA1 scores human-entered likelihood and impact, then produces a Markdown assessment. PA2 completes a bounded action-selection research module while keeping the decision-support scope and human review requirement.

## 2. Problem statement and specification
The PA1 prioritizer existed in `src/assessment.py` but its responsibilities and reporting boundary were implicit. The PA2 specification defines input validation, exact 0/1 knapsack behavior, deterministic tie rules, and resource-safe capacity. Full I/O and FR/NFR appear in `docs/specification.md`.

## 3. Architecture and implementation
The trust-boundary validation in `src/assessment.py` rejects invalid IDs, duplicate IDs, bool numeric values and negative costs/budgets without mutating caller input. The optimizer sorts normalized records and runs exact dynamic programming with capacity `min(budget, sum(costs))`. Equal objective scores prefer lower cost; sorted processing gives lexicographic tie selection. `prioritize_actions` remains available with the PA1 two-field response. `prioritize_actions_report` exposes the four-field structured result, and `prioritization_markdown` renders a section. The current main workflow in `src/main.py` has no candidate-action/budget schema, so the adapter is documented as standalone rather than silently changing existing reports.

## 4. Verification and results
Acceptance coverage is in `tests/test_prioritization.py`; existing unittest coverage remains in `tests/test_assessment.py` and `tests/test_prioritize_actions.py`. The supplied local run used `py -m pytest -v` on Windows with Python 3.15.0, pytest 9.2.0, and pluggy 1.7.0. It collected 23 tests and reported **23 passed in 0.13s**, with no failures. The AC-01..AC-08 and adapter outcomes are recorded in `docs/verification-results.md`. This is a single test run, not a benchmark or coverage measurement.

## 5. Threat model, limitations, and discussion
The threat model in `docs/architecture-and-threat-model.md` covers malformed inputs, ambiguous IDs, mutation, budget-driven memory exhaustion, unstable ties, and Markdown table integrity. This is not a legal compliance determination. Scores remain human-provided, the score scale is simplified, and the current application has no action-budget interface. The DP is bounded by total candidate cost but may still grow with a very large aggregate cost and item count.

## 6. Conclusion and defense
PA2 turns the prototype's prioritization into a documented, deterministic, testable module while preserving PA1 callers. For a 7–10 minute defense: (1) explain the PA1 risk workflow and gap (1 min); (2) show the specification and Option B decision (2 min); (3) trace input through validator, optimizer and adapter (2 min); (4) demonstrate tie behavior and budget cap (2 min); (5) present locally executed pytest results and limitations (1–3 min).

References and appendices: repository source, `docs/specification.md`, ADR, threat model, verification results, and development log.

