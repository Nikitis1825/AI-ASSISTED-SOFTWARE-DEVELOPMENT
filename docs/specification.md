# Specification: PA2 action prioritization

## PA1 observation
PA1's `src/assessment.py::prioritize_actions` already used exact 0/1 knapsack, rejected booleans, sorted IDs and capped the DP capacity by total item cost. PA2 makes validation, optimization, and reporting boundaries explicit while retaining the legacy result keys.

## Module I/O
Input: list/tuple of mappings `{id: nonblank unique string, score: integer 1..25, cost: positive integer}` and a nonnegative integer budget. Boolean numeric values are invalid. `prioritize_actions` returns `selected_ids` and `total_cost`. `prioritize_actions_report` adds `total_value` and `remaining_budget`. `prioritization_markdown` renders that adapter object.

## Requirements
FR1 validate all inputs before optimization. FR2 maximize total score within budget, choosing the lower-cost solution on equal score and lexicographically smallest sorted IDs on remaining ties. FR3 preserve inputs. FR4 provide structured reporting and Markdown.
NFR1 deterministic across input order. NFR2 memory bounded by sum of costs rather than untrusted budget. NFR3 Python 3.9 compatible.

## AI clarification example
Before: “Prioritize actions under a budget.” -> Question: “How should equal-value solutions be ordered?” -> Clarified: “Prefer lower total cost, then lexicographically smallest sorted selected IDs; reject bool integers and leave inputs unchanged.”

## Acceptance criteria
| ID | Acceptance criterion | Test |
|---|---|---|
| AC-01 | Exact optimum beats a greedy choice | `test_ac01_optimal_beats_greedy` |
| AC-02 | Empty input and zero budget return no selection | `test_ac02_empty_and_zero_budget` |
| AC-03 | Tie behavior is reproducible across input order | `test_ac03_ties_and_input_order_reproducibility` |
| AC-04 | Blank and duplicate IDs are rejected | `test_ac04_rejects_blank_duplicate_and_bad_ids` |
| AC-05 | bool and negative budget/cost are rejected | `test_ac05_rejects_bool_and_negative_values` |
| AC-06 | Input remains unchanged | `test_ac06_does_not_mutate_inputs` |
| AC-07 | Huge budget does not allocate by budget size | `test_ac07_large_budget_is_capped` |
| AC-08 | Tied selections use sorted lexicographic ID order | `test_ac08_stable_sorted_ids_on_ties` |
