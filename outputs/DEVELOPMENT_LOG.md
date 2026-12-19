# Development log

| Date/time | Task | Acceptance criteria | AI tool/model | Approach | Context provided | Implementation min | Verification min | Correction min | Defects | Decision and verification | Commit |
|---|---|---|---|---|---|---:|---:|---:|---|---|---|
| YYYY-MM-DD HH:MM | Project definition | AC-1..AC-10 | — | Human planning | Assignment PDF and thesis topic | — | — | — | — | Risk formula and scope agreed | — |

## Interaction archive
Save each significant prompt and the full unedited AI response in a separate dated file. For Week 2 experiments, preserve A and B prompts/responses and implementation snapshots before corrections.

## Completed initial prototype checkpoint

- Initial commit: `ce56cf5` (created locally by the student).
- Automated development checks: 6 tests passed (run on 2026-12-19 in the project environment).
- Sample application run: `py -m src.main --input data/sample_assessment.json --output report.md` completed successfully.
- Output spot check: sample report contains two risks, scores 12 and 10, both High; band totals sum to two.
- Timing: not recorded during the initial implementation; do not estimate retroactively.
- Git identity in the commit shown to the assistant was `Nikita <твой-email>`; correct author email should be configured for future commits if desired.
- `.gitignore` added afterward for Python cache files and generated report. This housekeeping change still needs a local commit.
