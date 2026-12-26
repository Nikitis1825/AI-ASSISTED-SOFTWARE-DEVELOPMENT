# Architecture and threat model

```mermaid
flowchart LR
  I[Candidate mappings + budget] --> T[Validator / normalizer\ntrust boundary]
  T --> O[0/1 knapsack optimizer]
  O --> R[Reporter adapter]
  R --> M[Markdown helper]
  R --> S[Structured result]
  Main[Existing src.main JSON workflow] --> Report[src.report]
```

The prioritizer is currently a standalone boundary; the main assessment report workflow remains unchanged.

| Threat | Component | Consequence | Security Control & Verification |
|---|---|---|---|
| Boolean sneaks in as integer | Validator | Incorrect cost/score/budget | Explicit bool rejection; AC-05 |
| Duplicate or blank identifier | Validator | Ambiguous output or invalid links | Require nonblank unique IDs; AC-04 |
| Negative or malformed resource values | Validator | Invalid optimization | Range/type checks; AC-05 |
| Caller data changes unexpectedly | Validator/optimizer | Corrupted assessment state | Copy normalized scalar tuples; AC-06 |
| Huge supplied budget exhausts memory | Optimizer | Resource exhaustion | Cap capacity at sum of costs; AC-07 |
| Tie depends on input order | Optimizer | Unstable decisions | Sort normalized items; AC-03/08 |
| Markdown injection via pipe/newline | Reporter | Broken table | Escape pipes and flatten lines; adapter test |
