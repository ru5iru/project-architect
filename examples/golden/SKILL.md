---
name: changelog-check-task
description: Execute exactly one Changelog Check task from docs/TASKS.json with a focused change, real-entry-point verification, a short task record and a review-ready handoff.
---

# Execute one task

Paths are relative to the repository root. Read AGENTS.md first; it holds the rules and commands. This skill is the procedure.

0. Use the external skill the owner named for the Developer role in AGENTS.md, if it is available; say so if it is not. Ask the owner only about a real design choice or an unclear requirement, with a recommendation and alternatives.
1. Check Git status and the integration branch. Read docs/TASKS.json, the task's predecessors' records and the documents the task touches. Pick the first eligible TODO task or resume the active one. Stop on a blocker or an unrelated change in the way. State the objective, scope and checks. Create `task/<id>-<slug>`, copy docs/templates/TASK_RECORD.md to docs/evidence/<ID>.md and set the task IN_PROGRESS.
2. Make the smallest coherent change with its tests. Add no pattern, dependency or feature the task does not need. Owner approval for material decisions; ADR only for significant ones.
3. Run the acceptance checks and these quality commands: `python tools/check_repository.py .` checks the plan and records. `python -m unittest discover -s tests` runs the tests once they exist (CLC-001 creates them). Test the parser on small strings and the CLI on hand-written fixture files under `tests/fixtures/`, including empty, missing, invalid-encoding and out-of-order cases. Gate: CLC-002 depends on the parser decision in docs/adr/0001-plain-python-standard-library.md.. Then use the result through the task's real entry point (its `surface`) and note the input and the output you saw; for an `internal` task, name the `wiredBy` task. Read your diff. Fix failures within scope and record what you tried.
4. Finish the record, briefly: what changed, how it was exercised, stand-ins left behind (with the task that removes each), design documents you updated or why none, decisions and follow-ups only if real. Set `Local acceptance: PASS` only if every criterion passed. Mark the task DONE (candidate), or BLOCKED with the unblock action. Run the checker.
5. Stage explicit paths, review the staged diff and commit with `Task: <ID>` if authorized. Report the task, outcome, branch, evidence path, tests, risks and the next eligible task, conditional on acceptance. Stop.

## Batches
Only with the owner's approval, for consecutive tasks of one phase: run 1-5 per task, each with its own record, commit and checks, and stop at the first failure, blocker or gate.

## Adopted projects
Use the agreed branch and tracker, and the checker with `--brownfield`. Keep historical IDs and records. Compare checks with the recorded baseline and report old failures separately.
