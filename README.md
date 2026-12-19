# Risk-oriented personal data protection assessment prototype

Educational decision-support prototype for organizing system risks and prioritizing follow-up actions. It does not issue a legal compliance opinion. Likelihood and impact are human-assigned ratings from 1 (low) to 5 (very high); score = likelihood × impact.

## Run

Requires Python 3.10 or later; no third-party packages.

```powershell
py -m src.main --input data/sample_assessment.json --output report.md
```

The prototype validates input, calculates transparent risk scores, sorts by score descending (then impact descending, then risk ID ascending), and writes a Markdown report plus band counts.

## Components

- `src/catalog.py`: validates control catalog records.
- `src/assessment.py`: validates risks, scores and orders them.
- `src/report.py`: builds a report from already-scored records.
- `src/main.py`: loads JSON and connects the components.

JSON interfaces are illustrated in `data/sample_assessment.json`. The experimental prioritization algorithm considering control effectiveness and implementation effort is intentionally not implemented in this initial version.

## Development tests

Run `py -m unittest discover -s tests` after implementing. Development tests are safe to share with the AI. Evaluation cases are kept in the separate private file `outputs/PRIVATE_EVALUATION_TESTS.md`; do not provide it to the AI during the Week 2 comparison.

## Risk bands

1–4 Low; 5–9 Moderate; 10–16 High; 17–25 Critical.
