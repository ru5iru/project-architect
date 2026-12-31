---
name: {{PROJECT_SLUG}}-task
description: Execute exactly one {{PROJECT_NAME}} task from docs/TASKS.json with a focused change, real-entry-point verification, a short task record and a review-ready handoff.
---

# Execute one task

Paths are relative to the repository root. Read AGENTS.md first; it holds the rules and commands. This skill is the procedure. It improves as the project teaches you things: see step 4 and docs/LEARNINGS.md.

0. Use the external skill the owner named for the Developer role in AGENTS.md, if it is available; say so if it is not. Ask the owner only about a real design choice or an unclear requirement, with a recommendation and alternatives.
1. Check Git status and the integration branch. Read docs/TASKS.json, the task's predecessors' records, the active lessons in docs/LEARNINGS.md that apply, and the documents the task touches. Pick the first eligible TODO task or resume the active one. Stop on a blocker or an unrelated change in the way. State the objective, scope and checks. Create `task/<id>-<slug>`, copy docs/templates/TASK_RECORD.md to docs/evidence/<ID>.md and set the task IN_PROGRESS.
2. If docs/quality/test-cases.json exists, read the cases for the task's requirements first and build against them; tell the owner when a case looks wrong instead of changing it. Make the smallest coherent change with its tests. Add no pattern, dependency or feature the task does not need. Owner approval for material decisions; ADR only for significant ones.
3. Run the acceptance checks and these quality commands: {{QUALITY_COMMANDS_AND_GATES}}. Then use the result through the task's real entry point (its `surface`) and note the input and the output you saw; for an `internal` task, name the `wiredBy` task. Read your diff. Apply the secure-coding checklist when the task handles input, files, sign-in, queries or output (validate on the server, parameterize queries, encode output, check permissions on the server, no secrets in code or logs). Fix failures within scope and record what you tried.
4. Finish the record, briefly: what changed, how it was exercised, stand-ins left behind (with the task that removes each), design documents you updated or why none, any shortcut taken (tech debt: what, why, cost of leaving it), decisions and follow-ups only if real. If the task taught something the next one would otherwise relearn (a command that behaved differently, a pitfall, an unwritten convention, a repeated review finding), add or update one line in docs/LEARNINGS.md and name it in the Handoff (`Learnings: L-nnn` or `Learnings: none`). If a lesson should become a rule, or the wording of AGENTS.md or this skill should change, put the exact proposed wording in your report for the owner; never edit those files yourself. Set `Local acceptance: PASS` only if every criterion passed. Mark the task DONE (candidate), or BLOCKED with the unblock action. Run the checker.
5. Stage explicit paths, review the staged diff and commit with `Task: <ID>` if authorized. Report the task, outcome, branch, evidence path, tests, risks and the next eligible task, conditional on acceptance. Stop.

## Batches
Only with the owner's approval, for consecutive tasks of one phase: run 1-5 per task, each with its own record, commit and checks, and stop at the first failure, blocker or gate.

## Adopted projects
Use the agreed branch and tracker, and the checker with `--brownfield`. Keep historical IDs and records. Compare checks with the recorded baseline and report old failures separately.
