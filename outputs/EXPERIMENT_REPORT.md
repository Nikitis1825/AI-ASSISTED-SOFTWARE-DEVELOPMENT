# Comparative Experiment Report

## Evaluating the Impact of Project Context on AI-Assisted Software Development

### Abstract
This practical assignment investigates how project context relates to an AI-generated implementation of a budget-constrained risk-remediation prioritization function. Two first responses attributed by the student to Sonnet 5.5 were compared: Scenario A received the task alone, while Scenario B received the same task plus project information and additional implementation constraints. The reported generation times were 6 seconds and 12 seconds. Both solutions use dynamic programming for the 0/1 knapsack problem. A shared exploratory suite found that both returned optimal solutions on ordinary, boundary, and selected invalid-input cases. The responses differ in validation, return type, and tie behavior. Because Scenario B also received requirements absent from A, the experiment does not isolate context alone. Full implementation, verification, and correction times were not recorded. The results therefore support a narrow descriptive comparison, not a general causal claim.

### 1. Introduction
AI coding assistants can produce code from a task description, but they may need project context to fit an existing codebase. This assignment examines the effect of context on the correctness and usefulness of generated code.

The project is an educational prototype for risk-oriented assessment related to personal-data protection. Its baseline calculates risk scores from human-assigned likelihood and impact ratings, classifies risks, orders them, and produces a Markdown report. It does not make legal compliance determinations.

The experimental function, `prioritize_actions(risks, budget)`, selects remediation actions with maximum total risk score while keeping total cost within a budget. This is a 0/1 knapsack problem: each action is either selected once or not selected.

Research question: **How does additional project context affect the correctness and integration suitability of AI-generated code for this task?**

### 2. Baseline project and experimental task
The baseline is organized into catalog validation, risk assessment, report generation, and a command-line entry point. Existing risk scoring is likelihood multiplied by impact, with ratings from 1 to 5. The experimental function is intentionally separate from that score calculation; it consumes candidate IDs, scores, costs, and a budget.

The initial response comparison was performed before integration. Both responses were preserved as supplied. Scenario A returns a tuple `(ids, total_cost)`, while Scenario B returns a mapping containing `selected_ids` and `total_cost`. Therefore, a caller needs an adapter or a consistent interface choice during integration.

### 3. Experimental design
The student reported the same model label, Sonnet 5.5, for both runs. Scenario A received only the task text. Scenario B received the task plus project structure, module responsibilities, current scoring and validation conventions, and additional requirements about deterministic ties, input immutability, empty candidates, zero budget, and where the function should live.

| Condition | Context | Reported generation time | Testing before preservation |
|---|---|---:|---|
| A | Task description only | 6 seconds | Not reported |
| B | Task plus project details and extra constraints | 12 seconds | Not reported |

Both implementations use exact dynamic programming. A indexes states by attainable total score and stores minimum cost. B indexes states by cost and stores the maximum achievable score. Both are valid formulations of 0/1 knapsack for integer scores and costs.

A limitation in the experimental design is that B differed from A in more than context quantity: its prompt added explicit behavioral constraints. Consequently, any observed differences could result from those requirements as well as from project context. The model's exact backend/version and generation settings were not independently verified; the table records the model label supplied by the student.

### 4. Testing methodology and observations
Both frozen implementations were copied to separate files and exercised without corrections. A common exploratory suite covered nine checks: ordinary optimal selection, unaffordable candidates, empty input, zero budget, exact budget, a case where greedy selection would fail, boolean score rejection, boolean budget rejection, and input immutability. Both passed all nine.

Six supplementary probes examined tie behavior, duplicate identifiers, blank identifiers, an out-of-range score, non-iterable input, and a very large budget. Both reject duplicate IDs, reject an out-of-range score, reject non-iterable input, and handle a very large budget. Both return a valid result for a tied selection, but choose different IDs: A preserves input-order preference, while B chooses the lexically earlier ID. A accepts a whitespace-only ID; B rejects it. These two differences are recorded as behavioral differences, not retroactively counted as failures against a pre-registered requirement. The prompt given to A did not specify blank-ID rejection or a lexical tie rule.

The exploratory suite is not a statistically representative benchmark. It demonstrates selected properties only. The historical private evaluation cases were exposed in an earlier assistant conversation, so they were not treated as blind tests. The present checks are reported transparently as post-response exploratory checks.

### 5. Results
| Measure | Scenario A | Scenario B |
|---|---:|---:|
| Exploratory common checks passed | 9 / 9 | 9 / 9 |
| Supplementary probes | 4 shared behaviors; 2 differing behaviors | 4 shared behaviors; 2 differing behaviors |
| Reported first-response generation time | 6 s | 12 s |
| Full implementation time | Not recorded | Not recorded |
| Verification time | Not recorded | Not recorded |
| Correction time before initial comparison | Not recorded | Not recorded |
| Distinct defects under a predeclared common specification | Not determined | Not determined |

No pass-rate comparison is claimed for the supplementary probes because the original task did not define expected behavior for blank identifiers and tied optimal solutions. Under the shared core checks, each response passed 100% (9/9). This is a descriptive result for this small suite, not evidence that the implementations are equivalent in all cases.

### 6. Integration and regression verification
Scenario B was selected for integration because it explicitly validates that IDs are non-empty strings, states deterministic tie-breaking, rejects booleans as integers, and returns a structured mapping. This selection is an engineering choice based on the project needs and observed behavior; the core test results alone did not show a pass-rate advantage.

The B-style implementation was added to `src/assessment.py` as `prioritize_actions`. Eight new unit tests cover exact optimization, empty input, zero budget, cost tie-breaking, lexical tie-breaking, input immutability, invalid values and identifiers, and large budgets. The full project test suite was run: **14 tests passed** (the original six plus eight new tests). The generated sample report remains based on the baseline assessment function; the new experimental optimizer is a separate utility and is not yet wired into the report workflow.

### 7. Discussion and limitations
The two solutions independently chose dynamic programming and both found optimal selections in the shared exploratory cases. B is more explicit about validation and deterministic tie handling. A's score-indexed method avoids dependence on the magnitude of the budget, while B caps its cost dimension at the sum of candidate costs; both include a sensible cap for large budgets.

The experiment has several limitations. It uses one task and one reported model label, a small hand-selected test suite, and no independently verified model settings. The two prompts were not identical except for context: B included additional functional requirements. Timing captures only time to first response, not coding, verification, or correction time. The initial answer text was supplied in the chat rather than retrieved directly from an experiment platform, so raw platform metadata is unavailable. These constraints prevent a strong causal conclusion about context alone.

### 8. Conclusion
In this run, both first responses solved the core optimization examples tested. The extended-context response made more explicit assumptions and validation choices and was selected for integration. The exploratory evidence does not establish that project context alone caused better correctness, because the B prompt also contained extra requirements and the shared core checks produced equal results. A future controlled run should keep the task wording identical, vary only the context, predefine a blind evaluation suite, and record implementation, verification, and correction times separately.

### Appendix A. Reproducibility record
- Reported model: Sonnet 5.5 (student-reported label)
- Scenario A first response: 6 seconds (student-reported)
- Scenario B first response: 12 seconds (student-reported)
- Original development tests: 6 passed
- Post-integration full test suite: 14 passed
- Full implementation / verification / correction times: unavailable
- No experimental results have been fabricated or backfilled.


### Figure 1. Observed exploratory pass rate and first-response time

```text
Exploratory core checks passed (9 checks per condition)
A  ████████████████████  9/9 (100%)
B  ████████████████████  9/9 (100%)

First-response generation time (seconds; student-reported)
A  ██████                6
B  ████████████         12
```

The two panels use separate scales. Generation time is not total development time. The exploratory check results are from the checks described above, not the previously exposed private evaluation file.

### Appendix B. Data collection status

The student supplied the model label and first-response times. The evaluation performed in the project environment was exploratory and performed after the responses were frozen. No timer was running during full implementation, verification, or correction work, so those durations are unavailable. The original prompts differed in requirements as well as context. To avoid false precision, no inferred durations or defect totals are entered. For a future repeat, use a timer and record start/end times for implementation, verification, and correction separately.

### Appendix C. Submission checklist

The code and unit tests are in the repository. The development log records the initial prototype and comparative work. This report describes the research question, system, experimental conditions, methodology, findings, limitations, integration, and conclusion. The oral defence should demonstrate the baseline, explain A and B, show the tests and observed differences, and discuss why the evidence does not support a broad causal claim.
