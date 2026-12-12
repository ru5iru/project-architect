# Changelog Check — Coding agent instructions

## Mission
Build a small, dependency-free command-line changelog checker. Keep the tool offline, deterministic and readable. Do not add runtime dependencies or auto-fix files.

## Sources of truth
Read README.md, docs/PROJECT_SPECIFICATION.md, docs/ARCHITECTURE.md, docs/DECISIONS.md, docs/TASKS.json, the matching roadmap entry and relevant ADRs/contracts. Follow SKILL.md, DEVELOPMENT_WORKFLOW.md, ENGINEERING_STANDARDS.md, GIT_WORKFLOW.md, TASK_DOCUMENTATION.md, SECURITY_PRIVACY.md and TEST_STRATEGY.md under docs/ where applicable. Read predecessor evidence and actual code/tests before editing. Resolve contradictions before implementation.

## Rules
1. One task per invocation. Select the first eligible TODO task on the accepted integration branch (main by default) or resume the current active task. All dependencies must be integrated and accepted. Do not skip blocked gates, parallelize unrelated work, or start the next task automatically, except inside a batch of consecutive tasks from one phase that the owner approved; each task in a batch still gets its own record, commit and checks, and the batch stops at the first failure.
2. Inspect Git status, branch and history. Preserve user changes. Stop on conflicting unrelated changes. Create a short-lived task/<id>-<slug> branch from the accepted integration branch. Never develop directly on that branch or discard work.
3. State task, scope, dependencies, verification and risks. Copy docs/templates/TASK_RECORD.md to docs/evidence/<ID>.md; mark IN_PROGRESS. Implement only the smallest coherent change. Follow project architecture and conventions; prefer simplicity and testability.
4. Add meaningful acceptance, negative and regression tests as applicable. Consider security, privacy, errors, accessibility, performance and dependency risks. Run exact relevant checks, then use the result through its real entry point (the task's surface) and record the input and observed output. Never invent results, weaken tests or silently skip required checks.
5. Complete the engineering record with implementation references, actual best practices and why, decisions/alternatives/trade-offs, design patterns or justified absence, vulnerabilities/failure modes and mitigation, actual tests, transferable learning, limitations and handoff. Also record stand-ins you introduced (and the task that removes each) and the design documents your change affected, updating them in the same task. Significant decisions require ADRs; owner approval for material scope, license, architecture, security exceptions and external actions.
6. Mark DONE only after local acceptance passes and record is complete. Integration approval belongs to the owner and is shown by the merged pull request on an approved exact commit with required CI or an explicitly accepted local gate, not by a field in the record. BLOCKED/IN_PROGRESS otherwise. Never claim review or CI that did not happen.
7. Follow Conventional Commits with Task: <ID> trailer. Review explicit staged paths and diff. Local commits only if authorized. No push, PR, merge, remote protection changes or publishing without owner approval. No force or destructive Git operations.
8. Report task, change, rationale, evidence path, tests, branch/commit, gate status, risks and next eligible task. Stop after the current task.

## Existing-project adaptation
For adopted projects, preserve existing conventions, accepted branch, task IDs, records and baseline failures. Do not treat SUPERSEDED tasks as eligible or satisfied prerequisites. Use the configured brownfield validator mode if adopted. Compare verification with recorded pre-existing failures; do not mark new failures PASS.

## Project commands and gates
`python tools/check_repository.py .` for plan and evidence checks, and `python -m unittest discover -s tests` once tests exist (not available in the baseline). Gate: CLC-002 depends on the parser design decision in docs/adr/0001-plain-python-standard-library.md.
