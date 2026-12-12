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
5. Use the result through its real entry point (the task's `surface`) and note the input and observed output. An `internal` task says so and names the task that wires it.
6. Update every design document, README or AGENTS.md line the change made inaccurate.
7. Write `docs/evidence/<ID>.md`.
8. Stop for review. Do not begin another task, except inside an approved batch.

## Local acceptance vs integration
Local acceptance means the task's checks pass on the task branch. Integration means the owner reviewed and merged it, with CI or an agreed local gate. Records state local acceptance only; the pull request and merge commit are the evidence of integration.

## Batches
The owner may approve a batch of consecutive tasks from one phase. Each task in the batch still gets its own branch or commit, record and checks, and the batch stops at the first failure, blocker or gate.

## Blocked tasks
Mark `BLOCKED`, write a record explaining the blocker and options, and ask the owner. Do not work around a gate.
