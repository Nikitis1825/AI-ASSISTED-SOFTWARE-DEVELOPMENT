# Risk-oriented personal data protection assessment prototype

Educational decision-support prototype; not a legal compliance opinion.

## Requirements and setup
Python 3.9 or later; the source uses Python 3.9-compatible syntax. Core app has no third-party dependencies. The supplied verification run used Python 3.15.0 and pytest 9.2.0 (23 passed in 0.13s). Install pytest in your environment to run acceptance tests.

```powershell
py -m src.main --input data/sample_assessment.json --output report.md
py -m pytest -v
```

The CLI loads JSON, validates controls and risks, scores likelihood × impact, and writes Markdown. The PA2 prioritizer can be called from Python:

```python
from src.assessment import prioritize_actions, prioritize_actions_report, prioritization_markdown
items = [{"id": "A1", "score": 12, "cost": 4}]
result = prioritize_actions_report(items, 5)
print(prioritization_markdown(result))
```

## Components
`src/catalog.py` validates controls; `src/assessment.py` validates/scorers risks and provides PA2 prioritization; `src/report.py` builds the existing assessment report; `src/main.py` connects the existing JSON workflow. The budget adapter is standalone because the current input schema has no candidate-action budget.

## PA2 documentation
See `docs/specification.md`, `docs/adr-001-prioritization-architecture.md`, `docs/architecture-and-threat-model.md`, `docs/verification-results.md`, `docs/development-log.md`, and `docs/report-pa2.md`.

Historical PA1 notes remain in `outputs/DEVELOPMENT_LOG.md`.

