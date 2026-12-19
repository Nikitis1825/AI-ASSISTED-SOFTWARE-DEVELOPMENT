# Development log

| Date/time | Task | Acceptance criteria | AI tool/model | Approach | Context provided | Implementation min | Verification min | Correction min | Defects | Decision and verification | Commit |
|---|---|---|---|---|---|---:|---:|---:|---|---|---|
| 2026-12-19 14:30 | Project definition | AC-1..AC-10 | — | Human planning | Assignment PDF and thesis topic | — | — | — | — | Risk formula and scope agreed | — |

## Interaction archive
Save each significant prompt and the full unedited AI response in a separate dated file. For Week 2 experiments, preserve A and B prompts/responses and implementation snapshots before corrections.

## Completed initial prototype checkpoint

- Initial commit: `ce56cf5` (created locally by the student).
- Automated development checks: 6 tests passed (run on 2026-12-19 in the project environment).
- Sample application run: `py -m src.main --input data/sample_assessment.json --output report.md` completed successfully.
- Output spot check: sample report contains two risks, scores 12 and 10, both High; band totals sum to two.
- Timing: not recorded during the initial implementation; do not estimate retroactively.
- Git identity in the commit shown to the assistant was `Nikita <твой-email>`; correct author email should be configured for future commits if desired.
- `.gitignore` was added and included in the student-reported GitHub commit.

## Comparative experiment and integration update

- Frozen Scenario A and B responses supplied by student; reported model label: Sonnet 5.5.
- Student-reported first-response times: A 6 seconds; B 12 seconds. These are generation times only.
- Exploratory common suite: A passed 9/9; B passed 9/9. Six supplementary probes showed shared handling of duplicates, out-of-range score, non-iterable input, and large budget; differed on lexical tie selection and whitespace-only identifiers.
- The prompt conditions were not identical except for context: B included additional requirements. This confounds attribution of any behavioral difference to context alone.
- Integrated B-style `prioritize_actions` in `src/assessment.py`; added eight tests in `tests/test_prioritize_actions.py`.
- Full suite after integration: 14 tests passed.
- Full implementation, verification and correction times were not measured; do not infer them from response seconds.
- Completed report saved as `outputs/EXPERIMENT_REPORT.md`; unavailable elapsed-time measurements are explicitly marked as not recorded.

