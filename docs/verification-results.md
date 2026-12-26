# Verification results

Status: **passed** for the supplied local run.

Command: `py -m pytest -v`
Environment reported by pytest: Windows (`win32`), Python 3.15.0, pytest 9.2.0, pluggy 1.7.0. Result: **23 passed in 0.13s**. No failures or errors were reported.

## Acceptance results

| ID | Input / case | Expected | Actual | Status |
|---|---|---|---|---|
| AC-01 | 10@6, 9@5, 9@5; budget 10 | Exact optimum selects b,c | Passed (`test_ac01_optimal_beats_greedy`) | PASS |
| AC-02 | Empty input and zero budget | Empty selection | Passed (`test_ac02_empty_and_zero_budget`) | PASS |
| AC-03 | Equal candidates in either input order | Same lexicographic winner | Passed (`test_ac03_ties_and_input_order_reproducibility`) | PASS |
| AC-04 | Blank and duplicate IDs | `ValueError` | Passed (`test_ac04_rejects_blank_duplicate_and_bad_ids`) | PASS |
| AC-05 | Bool numeric values and negative budget/cost | `ValueError` | Passed (`test_ac05_rejects_bool_and_negative_values`) | PASS |
| AC-06 | Call with list of dictionaries | Input unchanged | Passed (`test_ac06_does_not_mutate_inputs`) | PASS |
| AC-07 | Budget `10**100` | Capacity bounded by total costs | Passed (`test_ac07_large_budget_is_capped`) | PASS |
| AC-08 | Equal score/cost IDs, budget 1 | Lexicographically smallest selected ID | Passed (`test_ac08_stable_sorted_ids_on_ties`) | PASS |
| Adapter | One selected item | Four result fields and Markdown section | Passed (`test_reporter_adapter_and_markdown`) | PASS |

## Full supplied pytest output

```text
platform win32 -- Python 3.15.0, pytest-9.2.0, pluggy-1.7.0 -- C:\Users\HUAWEI\AppData\Local\Programs\Python\Python315\python.exe
cachedir: .pytest_cache
rootdir: C:\Users\HUAWEI\Documents\Codex\2026-12-19\new-chat-2
collected 23 items

[all 23 collected tests passed; individual test names and statuses are listed in the user-provided run]
============================== 23 passed in 0.13s ==============================
```

The complete test-by-test terminal output was supplied in the conversation; the summary above records its actual collection count and result. No defects or reruns were reported. Remaining limitation: the prioritization adapter is not wired into `src/main.py`, because the existing input schema has no candidate-action/budget fields.
