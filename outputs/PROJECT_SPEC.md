# Risk-Oriented Personal Data Protection Assessment Prototype

## Project definition (Week 1)

### Research problem
Organizations need a consistent way to identify and prioritize information-system risks related to personal-data protection. This educational prototype turns a small system inventory and a control catalog into transparent, explainable risk scores and a prioritized action list. It is not a legal compliance opinion and does not determine actual compliance with any jurisdiction's law.

### Research objective and question
Build and evaluate a modular prototype for risk-oriented assessment. Research question: how does project-specific context affect correctness of AI-generated implementation of the risk-prioritization function?

### Scope and assumptions
- One assessment concerns one information system.
- Likelihood and impact are integer ratings from 1 (low) to 5 (very high).
- Inherent risk score = likelihood × impact (range 1–25).
- Bands: 1–4 Low; 5–9 Moderate; 10–16 High; 17–25 Critical.
- A risk item links a threat/scenario, affected asset or data category, applicable control, likelihood, impact, and recommended action.
- Priority order is descending risk score; ties break by impact descending, then stable risk identifier ascending.
- Missing or invalid values are rejected with a useful error, never silently guessed.
- The prototype supports transparent decision support only. Applicability and legal interpretation are supplied by a human assessor.

### Components and interfaces
1. **Requirement catalog**: stores control ID, title, description, applicability note, and suggested evidence. Input/output: JSON records.
2. **Risk assessment**: validates risk records, calculates score and band, and sorts priorities. Input: risk records with likelihood/impact and linked control IDs. Output: scored records.
3. **Report builder**: converts scored records into a summary with counts by band and prioritized actions. Input: scored records and system metadata. Output: JSON and readable Markdown.

### Initial prototype functionality (implement in Week 1)
- Load system metadata, controls, and risk scenarios from JSON.
- Validate required fields and rating ranges.
- Calculate individual risk scores/bands and sort the list deterministically.
- Produce summary counts and a Markdown report.
- Keep interfaces between the three components explicit.

### Experimental functionality (leave unimplemented in Week 1)
An alternative prioritization algorithm that factors in control effectiveness and implementation effort, then compares candidate actions under a budget. Week 2 experiment asks the AI to implement this function under minimal and extended context. Do not include this algorithm in the initial prototype.

### Acceptance criteria (defined before AI-assisted implementation)
1. Valid likelihood and impact values 1–5 are accepted.
2. Score is exactly likelihood × impact.
3. Boundary scores map correctly: 4 Low, 5 Moderate, 9 Moderate, 10 High, 16 High, 17 Critical, 25 Critical.
4. A rating below 1, above 5, non-integer, or missing is rejected with a field-specific error.
5. Risk records referring to unknown control IDs are rejected or explicitly flagged; they are never silently treated as valid.
6. Priorities sort by score descending, then impact descending, then risk ID ascending.
7. Summary counts by risk band equal the scored records, including zero-count bands.
8. Markdown report includes system name, each risk ID, score, band, linked control, and recommended action.
9. Empty risk input yields a valid empty report with zero counts.
10. Components exchange data using documented JSON structures; report generation does not recalculate scores.

### Data formats
System JSON: `{"system_id":"...","name":"...","data_categories":[...]}`.
Control JSON: `{"control_id":"CTRL-1","title":"...","description":"...","applicability_note":"...","evidence_examples":[...]}`.
Risk JSON: `{"risk_id":"R-1","scenario":"...","data_category":"...","control_id":"CTRL-1","likelihood":3,"impact":4,"recommended_action":"..."}`.
Scored output adds `score` and `band`.

### Development tests (safe to share with the AI during implementation)
D1 Typical: likelihood 3, impact 4 => score 12, High.
D2 Typical: likelihood 2, impact 2 => score 4, Low.
D3 Boundary: likelihood 1, impact 5 => score 5, Moderate.
D4 Boundary: likelihood 5, impact 5 => score 25, Critical.
D5 Invalid input: likelihood 0 => validation error naming likelihood.
D6 Invalid input: impact 5.5 => validation error naming impact.

### Week 2 controlled comparison
Independent variable: context condition (A minimal task-only; B task plus README, interfaces, and development tests). Dependent measures: evaluation test pass rate, distinct defects, and total development time (implementation + verification + correction). Hold constant: AI model/version, task wording, initial prototype, environment, evaluation suite, and use of first response only. Prevent access to prior conversations/files not explicitly included in each condition. Save prompts, raw responses, implementations, timestamps, test results, and commit IDs before corrections. Evaluation tests must remain separate from all AI-facing context.

### Metric definitions
- TPR = passed evaluation tests / total evaluation tests × 100%.
- ND = count of distinct root-cause defects (multiple failures from one root cause count once), with rationale documented.
- TDT = implementation minutes + verification minutes + correction minutes.
No results are pre-filled or fabricated.

### Limitations
Small test suite, one model/version, one task, subjective likelihood/impact inputs, simplified risk formula, and educational control catalog. Results cannot establish general AI performance or legal compliance.
