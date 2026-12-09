# Git workflow

## Branches
Integration branch: {{INTEGRATION_BRANCH}}. One short-lived branch per task: `task/<id>-<slug>`. Do not commit directly to the integration branch.

## Commits
Conventional Commits with a `Task: <ID>` trailer. Stage only intended files. Commit locally only when the owner authorized it.

## Review and integration
The owner reviews each task. Do not push, open pull requests, merge, tag or publish without explicit permission. Do not claim integration before approval and CI (or the agreed local gate).

## Rollback
{{HOW_TO_REVERT_A_TASK_SAFELY}}

## Identity
Use the owner's configured identity. Never modify global Git settings.
