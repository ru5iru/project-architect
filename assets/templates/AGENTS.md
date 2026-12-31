# {{PROJECT_NAME}} — working rules

Purpose: the rules and commands for anyone, human or agent, changing this repository.
Update when: a rule, command or convention changes.

## What this project is
{{PROJECT_CONSTRAINTS}}

## Read first
README.md, docs/PROJECT_SPECIFICATION.md, docs/ARCHITECTURE.md, docs/DECISIONS.md, docs/LEARNINGS.md, the task in docs/TASKS.json and its predecessors' records. Read the code you will change. If sources contradict each other, stop and resolve it before editing.

## Rules
1. One task per invocation, unless the owner approves a batch of consecutive tasks from one phase (each keeps its own record, commit and checks; the batch stops at the first failure). Take the first eligible TODO task whose prerequisites are accepted on the integration branch, or resume the active one. Do not start the next task on your own. Tasks run in parallel only when the plan sets `maxActive` above 1, the lead assigns them, and their `touches` do not overlap.
2. Check `git status` and the branch first. Keep the owner's changes. Work on a short-lived `task/<id>-<slug>` branch, never on the integration branch.
3. Copy docs/templates/TASK_RECORD.md to docs/evidence/<ID>.md, set the task IN_PROGRESS, make the smallest coherent change, and test it, including failure paths.
4. Before DONE, use the result through its real entry point (the task's `surface`) and record the input and what you observed. A check you did not run is NOT RUN, never PASS.
5. Update the design documents your change made untrue, in the same task. Do not create a document unless docs/DECISIONS.md names the trigger for it.
6. Mark DONE only when local acceptance passes and the record is complete. Review, CI and merge belong to the owner; do not claim them.
7. Ask the owner before changing scope, architecture, licenses, security posture or anything outside the repository. A significant, hard-to-reverse decision gets an ADR from docs/templates/ADR.md; a smaller one is a row in docs/DECISIONS.md.
8. Add a lesson to docs/LEARNINGS.md if the next task would otherwise relearn it, and note `Learnings:` in the record. Propose, never apply, changes to this file or the task skill.
9. Report the task, what changed, the evidence path, test results, risks and the next eligible task. Stop.

## Git
Conventional Commits with a `Task: <ID>` trailer. Stage explicit paths and review the diff. Commit locally only when authorized. No push, PR, merge, tag, force-push or history rewrite without approval. Roll back accepted work with a reviewed revert.

## Documentation
Every document states its purpose and when it is updated. Each fact lives in one file; link instead of repeating. Update the documents a change makes untrue, in the same task. Keep to the budgets: README 600 words, AGENTS 700, specification 1000, architecture 1200, decisions 1200, UX 800; detail belongs in tests and code. Record decisions, not conversations, and no absolute local paths. Add an optional document (data model, interfaces, security, tests, release, third-party notices) only for a real need, naming the reason in docs/DECISIONS.md.

## Quality
If docs/quality/ exists, the test catalog (`test-cases.json`) and defect register (`defects.json`) are the source of truth; the Markdown summaries are generated from them with `tools/check_quality.py --render`. A case is PASS only with a run date, commit and evidence; anything else is NOT RUN.

## Team
Roles the owner may call: Business Analyst, Product Manager, Architect, UI/UX Designer, Developer, QA/Tester, DevOps/Security. Each speaks when called, asks one question at a time with a recommendation and alternatives, and records decisions in docs/DECISIONS.md.

External skills by role (a role uses one only if it is available, and says so if it is not):
{{EXTERNAL_SKILLS_BY_ROLE_OR_NONE_NAMED}}

Trial log: if `trial-log/` exists, the project is in a trial; append entries to `trial-log/session.md` as `trial-log/README.md` describes, never with secrets. Otherwise ignore this line.

Diagram format: {{DIAGRAM_FORMAT_OR_NOT_YET_CHOSEN}}. Ask the owner before drawing if it is not chosen.

## Commands and conventions
{{QUALITY_COMMANDS_AND_GATES}}

## Adopted projects
Keep the existing branch, tracker, task IDs and records. Run the checker with `--brownfield`. SUPERSEDED tasks are never eligible or a satisfied prerequisite. Report failures that existed before your change separately.
