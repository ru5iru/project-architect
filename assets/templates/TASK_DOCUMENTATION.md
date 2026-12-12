# Task documentation

## Learning record
Every task, including research, docs and blocked tasks, produces `docs/evidence/<ID>.md` from [templates/TASK_RECORD.md](templates/TASK_RECORD.md). A `DONE` task has `Local acceptance: PASS`. Integration approval is not recorded here; the merged pull request is the evidence.

The record has three sections that guard against work that is done but unusable:
- **Exercised through:** the entry point you used, the input and the observed output. An `internal` task says so and names its `wiredBy` task.
- **Stand-ins introduced:** anything fake (stub, fixture, constant) and the task that removes it. A stand-in must never appear to a user as the real thing.
- **Documents affected:** the design documents, README and AGENTS.md you updated because of this change, or `None` with the reason.

## Evidence quality
- Record the actual commands, environment and results. Mark anything not run as NOT RUN.
- Distinguish observed facts from hypotheses.
- Link files or symbols that support each claim. Do not copy secrets or private data into records.

## Architecture decision records
Create an ADR from [templates/ADR.md](templates/ADR.md) in `docs/adr/` for any significant, hard-to-reverse or cross-cutting decision, and link it from the task record.

## Illustrative example
{{LINK_TO_THE_LABELED_ILLUSTRATIVE_RECORD}} It is not real evidence.
