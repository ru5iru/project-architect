# Starter verification

Purpose: the baseline checks actually run when this repository was generated.
Update when: never normally; later checks belong in task records.

Baseline checks only. This is not roadmap task completion. All tasks remain TODO.

- Environment: not recorded; this is an illustrative sample.
- Commit or state verified: not applicable.

| Check | Command | Result (PASS/FAIL/NOT RUN) | Evidence |
|---|---|---|---|
| Plan and evidence check | `python tools/check_repository.py . --baseline` | NOT RUN in the sample itself; run by the skill's CI | none |
| Checker tests | `python -m unittest discover -s tests` | NOT RUN | No tests exist until CLC-001 |
| Whitespace | `git diff --check` | NOT RUN | none |

## Not run and why
Everything above: the sample is a static illustration, not a verified project.

## Unresolved issues
No test runner exists yet; CLC-001 owns it.

A checker validates structure, not technical correctness.
