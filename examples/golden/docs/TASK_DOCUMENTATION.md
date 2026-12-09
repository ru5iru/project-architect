# Task documentation

## Learning record
Every task, including docs and blocked tasks, produces `docs/evidence/<ID>.md` from [templates/TASK_RECORD.md](templates/TASK_RECORD.md). A `DONE` task has `Local acceptance: PASS` and an `Integration gate` of `PENDING` or `ACCEPTED`.

## Evidence quality
- Record actual commands, environment and results. Mark anything not run as NOT RUN.
- Distinguish observed facts from hypotheses.
- Link files or symbols that support each claim. Do not copy secrets into records.

## Architecture decision records
Create an ADR from [templates/ADR.md](templates/ADR.md) in `docs/adr/` for any significant or hard-to-reverse decision, and link it from the task record.

## Illustrative example
The skill distribution includes a labeled illustrative record, `assets/examples/TASK_RECORD.example.md`. It is not real evidence and is not copied into generated projects.
