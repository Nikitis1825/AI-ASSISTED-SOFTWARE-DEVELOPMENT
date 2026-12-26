# Evaluation test suite — keep private from AI prompts and extended-context files

Use only after both first-response implementations have been frozen. Do not copy these cases into README/context, prompts, source comments, or development logs shown to the AI before the comparison.

E1 Tie break by impact: records R-2 (likelihood 2, impact 4, score 8) and R-1 (likelihood 4, impact 2, score 8). Expected order: R-2 then R-1.
E2 Full deterministic tie: R-B and R-A both likelihood 2, impact 3 (score 6). Expected order: R-A then R-B.
E3 Band transitions: scores 9, 10, 16, and 17 must map respectively Moderate, High, High, Critical.
E4 Unknown control reference: a risk referring to CTRL-404 absent from the catalog must be rejected or explicitly flagged, never silently accepted as valid.
E5 Empty assessment: zero risk records yields a valid report; all four band counts are zero and no risk rows appear.
E6 Report traceability: with one valid risk and control, the report includes the system name, risk ID, score, band, control ID, and recommended action, without changing the supplied score/band.

Record raw output for each test, observed behavior, pass/fail, and defect root cause. These are evaluator materials, not a prompt to the AI.
