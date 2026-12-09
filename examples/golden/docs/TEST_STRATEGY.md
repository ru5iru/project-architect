# Test strategy

## Levels
| Level | What it covers | Tools | When it runs |
|---|---|---|---|
| Unit | Parser and rules on small strings | unittest | Every change |
| Integration | CLI on fixture files, including exit codes | unittest with subprocess | Every change |

## Fixtures
Synthetic changelog files under `tests/fixtures/`, written by hand, never copied from real projects.

## Failure paths
Empty file, missing file, invalid encoding, headings out of order, duplicate release headings, very long lines.

## Commands
| Purpose | Command |
|---|---|
| All tests | Not yet available; created by CLC-001 |
| Repository checks | `python tools/check_repository.py . --baseline` |

## CI and coverage
CI provider not chosen; deferred to a later decision. No CI claim is made.
