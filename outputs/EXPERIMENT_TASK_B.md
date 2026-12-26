# Extended-context experimental task (Condition B)

Implement a function `prioritize_actions(risks, budget)` in the existing project. Each risk has an integer score from 1 to 25 and an integer remediation cost greater than zero. Choose a subset of actions whose total cost does not exceed the budget and whose total risk score is as large as possible. Return selected risk IDs and total cost. Reject invalid inputs. Preserve existing behavior and interfaces. Do not change other files. Return the complete implementation and a short explanation.

## Project context
- Python 3.10+, standard library only.
- Components: `src/catalog.py` validates control catalog records; `src/assessment.py` validates, scores and orders risks; `src/report.py` builds a report from scored records; `src/main.py` connects components.
- Existing scoring: likelihood × impact; ratings are integers 1–5; bands are 1–4 Low, 5–9 Moderate, 10–16 High, 17–25 Critical.
- Existing deterministic ordering: score descending, impact descending, risk ID ascending.
- Validation rejects booleans as ratings, missing/invalid fields and unknown control IDs.
- Existing development suite is in `tests/test_assessment.py`; these tests concern current scoring and validation.
- Keep the new algorithm separate from existing assessment scoring. It must be deterministic, validate budget and each candidate, and avoid mutating inputs. Define tie behavior in code/docstring. Empty candidates and zero budget should be handled deliberately.
- There are three modules with explicit interfaces, but the new function should live in `src/assessment.py` unless a compelling interface reason suggests otherwise.
- Experimental feature is not part of the initial prototype and should not be added until the comparative runs are frozen.

Do not infer or add legal compliance conclusions. Return the complete implementation and a short explanation.
