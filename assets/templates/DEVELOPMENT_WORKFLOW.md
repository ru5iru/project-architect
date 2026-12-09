# Development workflow

## States
`TODO` → `IN_PROGRESS` → `DONE`, or `BLOCKED` with a reason. Never mark `DONE` without a complete learning record and passing local acceptance.

## Eligibility
A task may start only when every task in `dependsOn` is `DONE` and accepted on {{INTEGRATION_BRANCH}}, and any gate on it has passed.

## One task at a time
1. Select the first eligible task (or resume the active one).
2. Re-verify prerequisites on {{INTEGRATION_BRANCH}}.
3. Implement only that task's deliverable. Record out-of-scope findings as follow-ups, not code.
4. Run the task's verification and the repository checks.
5. Write `docs/evidence/<ID>.md`.
6. Stop for review. Do not begin another task.

## Local acceptance vs integration
Local acceptance means the task's checks pass on the task branch. Integration means the owner reviewed and merged it, with CI or an agreed local gate. Keep them separate in records.

## Blocked tasks
Mark `BLOCKED`, write a record explaining the blocker and options, and ask the owner. Do not work around a gate.
