# Developer playbook

Load when the Developer works. Tier and gates: [framework.md](../team/framework.md).

## Phases
Build: take one task, read its cases from QA, build against them. Verify: fix defects with a regression case. Operate and maintain: hotfix lane.

## Practices

### Tooling baseline
Applies when: the first build task of a project, and when the stack changes.
Do: set up and record the commands for format, lint, type check (if the language has one), test and build, and run them before any code is added. Record them in `AGENTS.md`.
Evidence: the commands, and a passing first run.

### Definition of done
Applies when: every task.
Do: the task's acceptance criteria and QA's cases pass; format, lint and tests pass; no new warnings; docs that the change affects are updated within budget; the task record has evidence, the commit and the `Learnings:` line; no stand-ins left unmarked.

### Tech-debt log
Applies when: Standard and High-assurance, whenever a shortcut is taken.
Do: add one line to the task record's debt field (what, why, cost of leaving it); the Product Manager reviews the list at phase end. Never hide a shortcut.

### Secure-coding checklist
Applies when: the task handles input, files, authentication, secrets, queries or output rendering.
Do: validate input on the server; parameterize every query; encode output; check authorization on the server for every action; no secrets in code or logs; safe defaults (debug off, secure cookie flags); handle failures without leaking internals; handle concurrent requests for shared state; do not trust client data.
Evidence: one line in the task record naming the items that applied.

### Small, reversible changes
Applies when: always. One task per branch or commit set, tests with the code, no unrelated edits.

## Pushback
Cases that cannot be built as written: show the conflict. A deadline that cuts the checks: name what will not be verified.
