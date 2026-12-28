# Starter verification

Purpose: the baseline checks actually run when this repository was generated.
Update when: never normally; later checks belong in task records.

Baseline checks only. This is not roadmap task completion. All tasks remain TODO.

- Environment: {{OS_RUNTIME_VERSIONS}}
- Commit or state verified: {{REVISION_OR_UNCOMMITTED}}

| Check | Command | Result (PASS/FAIL/NOT RUN) | Evidence |
|---|---|---|---|
| Plan and evidence check | `{{CHECK_COMMAND}}` | {{RESULT}} | {{SANITIZED_OUTPUT}} |
| Checker tests | `{{TEST_COMMAND}}` | {{RESULT}} | {{SANITIZED_OUTPUT}} |
| Whitespace | `git diff --check` | {{RESULT}} | {{SANITIZED_OUTPUT}} |
| Skill copies identical | {{COMMAND}} | {{RESULT}} | {{SANITIZED_OUTPUT}} |

## Not run and why
{{UNRUN_CHECKS_AND_REASONS}}

## Unresolved issues
{{ISSUES_AND_THE_TASKS_THAT_OWN_THEM}}

A checker validates structure, not technical correctness.
