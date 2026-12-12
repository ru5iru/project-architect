---
name: changelog-check-task
description: Execute exactly one Changelog Check roadmap task with focused implementation, testing, engineering learning documentation, Conventional Commits and a review-ready handoff.
---

# Execute one task

Paths relative to repo root. Read AGENTS.md and relevant docs. This skill applies to implementation, research, testing and docs tasks.

1. Inspect Git status/history, the accepted integration branch (main by default), docs/TASKS.json, matching roadmap, predecessor evidence and relevant contracts. Choose first eligible TODO or resume active task; verify prerequisites accepted and no unrelated conflicting changes. Stop on blocker. State objective, scope, risks and checks. Create task/<id>-<slug> branch; copy docs/templates/TASK_RECORD.md to docs/evidence/<ID>.md; set IN_PROGRESS.
2. Implement smallest coherent solution. Use project conventions, tests, synthetic fixtures and security boundaries. Record significant decisions in ADR; request owner approval when necessary. Avoid unrelated work and unnecessary patterns/dependencies.
3. Run acceptance checks and configured quality commands: `python tools/check_repository.py .` for plan and evidence checks, and `python -m unittest discover -s tests` once tests exist (not available in the baseline). Gate: CLC-002 depends on the parser design decision in docs/adr/0001-plain-python-standard-library.md.. Then use the result through the task's real entry point (its `surface` in docs/TASKS.json) and record the input and the output you actually observed; for an `internal` task say so and name the `wiredBy` task. Review actual diff. Investigate failures within task scope, record attempts/fixes. Never fabricate or skip required checks silently.
4. Complete task record under docs/evidence/ with file/symbol references, applied practices and why, alternatives and consequences, patterns or justified absence, risks/failures/security mitigations, exact observed test results, lessons, follow-ups and handoff. List stand-ins you introduced and the task that removes each, and update every design document, README and AGENTS.md line your change made inaccurate (or write None with the reason). Set Local acceptance: PASS only if all criteria pass; do not record integration approval in the record, the pull request and merge are the evidence. Mark DONE for local candidate, BLOCKED/IN_PROGRESS otherwise. Run plan/evidence checker.
5. Stage explicit task files, review staged diff, create Conventional Commit with Task: <ID> if authorized. Follow docs/GIT_WORKFLOW.md for owner review and CI/local integration. Never auto-merge or fabricate review. Return task, local outcome, integration status, branch/commit, changed files, evidence link, tests, risks and next eligible task conditional on acceptance. Stop.

## Batches
One task per invocation, unless the owner approves a batch of consecutive tasks from one phase. Then run steps 1-5 for each task in order, each with its own record, commit and checks, and stop at the first failure, blocker or gate.

## If this is an adopted project
Use the agreed existing integration branch, tracker and documented checker command (including --brownfield if the canonical adopted contract is used). Preserve historical IDs and evidence; SUPERSEDED is never eligible or a satisfied prerequisite. Compare checks against the recorded baseline; report pre-existing failures separately and do not bypass acceptance.
