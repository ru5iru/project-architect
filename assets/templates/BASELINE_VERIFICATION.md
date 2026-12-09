# Existing-project baseline verification

- Inspected commit / branch and dirty state: {{REVISION_AND_STATE}}
- Environment, scope and authorization: {{ENVIRONMENT_SCOPE_AUTHORIZATION}}

| Command/check | Baseline result (PASS/FAIL/NOT RUN) | Exit code / sanitized evidence | After adoption | Difference / explanation |
|---|---|---|---|---|
| {{CHECK}} | {{RESULT}} | {{EVIDENCE}} | {{AFTER_RESULT}} | {{DELTA}} |

## Pre-existing failures and limitations
{{KNOWN_FAILURES_AND_NOT_RUN}}

## Proposed verification/remediation tasks
{{TASKS_AND_GATES}}

## Integration status
{{OWNER_REVIEW_AND_CI_STATUS}}

No test or approval may be inferred; distinguish an unrun check from a passed one.
