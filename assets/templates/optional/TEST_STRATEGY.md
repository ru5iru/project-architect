# Test strategy

Purpose: how this project is tested where that is not obvious.
Update when: a test level, fixture or command changes.

## Levels
| Level | What it covers | Tools | When it runs |
|---|---|---|---|
| Unit | {{UNITS}} | {{TOOLS}} | {{WHEN}} |
| Integration | {{BOUNDARIES}} | {{TOOLS}} | {{WHEN}} |
| End to end or manual | {{USER_FLOWS}} | {{TOOLS_OR_STEPS}} | {{WHEN}} |

## Fixtures
Synthetic data only. {{WHERE_FIXTURES_LIVE_AND_HOW_THEY_ARE_MADE}}

## Failure paths
{{INVALID_INPUT_TIMEOUTS_PARTIAL_FAILURE_AND_REGRESSIONS_TO_COVER}}

## Commands
| Purpose | Command |
|---|---|
| All tests | `{{COMMAND_OR_NOT_YET_AVAILABLE}}` |
| Repository checks | `{{CHECK_COMMAND}}` |

## CI and coverage
{{CI_PROVIDER_AND_GATES_OR_EXPLICITLY_DEFERRED}} Do not claim CI ran unless it was observed.
