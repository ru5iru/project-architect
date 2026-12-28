# Contributing to {{PROJECT_NAME}}

Purpose: how an outside contributor sets up and submits a change.
Update when: the setup or review process changes.

## Setup
{{ACTUAL_SETUP_STEPS}}

## Task lifecycle
Work happens one task at a time from [docs/TASKS.json](docs/TASKS.json): `TODO` → `IN_PROGRESS` → `DONE` (or `BLOCKED`). A task is eligible only when all its dependencies are accepted on the integration branch. See [docs/DEVELOPMENT_WORKFLOW.md](docs/DEVELOPMENT_WORKFLOW.md).

## Before opening a review
1. Run `{{CHECK_COMMAND}}` and the tests listed in [docs/TEST_STRATEGY.md](docs/TEST_STRATEGY.md).
2. Complete the learning record in `docs/evidence/<ID>.md` from [docs/templates/TASK_RECORD.md](docs/templates/TASK_RECORD.md).
3. Report actual results. A check that was not run is NOT RUN, never PASS.

## Commits and reviews
Follow [docs/GIT_WORKFLOW.md](docs/GIT_WORKFLOW.md). Do not push, merge or publish without the owner's explicit permission.

## Security
Report vulnerabilities as described in [docs/SECURITY_PRIVACY.md](docs/SECURITY_PRIVACY.md). Never commit secrets or private data.
