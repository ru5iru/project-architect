> **Illustrative sample.** This is a small generated repository for a fictional project, kept to show the expected structure and level of detail. It is not a real project and none of its claims are real evidence.

# Changelog Check

A command-line tool that checks that a project's CHANGELOG.md follows a consistent heading structure and reports violations with line numbers, so release notes stay reviewable.

**Status:** pre-development baseline. No roadmap task is implemented. See [docs/TASKS.json](docs/TASKS.json).

## Confirmed scope
- In scope (MVP): parse a Markdown changelog, report heading violations with line numbers, exit non-zero on violations.
- Non-goals: fixing files automatically, supporting formats other than Markdown, network access.

## Architecture summary
One small Python module with a parser, a rule set and a reporter, using only the standard library. See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## Prerequisites
Python 3.9 or newer.

## Commands
| Purpose | Command |
|---|---|
| Plan and evidence check | `python tools/check_repository.py . --baseline` |
| Tests | Not yet available; created by CLC-002 |

The starter check script (`tools/check_repository.py`) is copied from the skill's `scripts/` directory when a real project is generated. It is omitted from this sample, which the skill's CI validates with that script directly.

## Documentation map
| Need | File |
|---|---|
| Requirements | [docs/PROJECT_SPECIFICATION.md](docs/PROJECT_SPECIFICATION.md) |
| Decisions and open questions | [docs/DECISIONS.md](docs/DECISIONS.md) |
| Plan and order | [docs/IMPLEMENTATION_ROADMAP.md](docs/IMPLEMENTATION_ROADMAP.md) |
| How agents work here | [AGENTS.md](AGENTS.md) |

## First task
CLC-001 Set up project layout and test runner.

## Known limitations
Nothing is implemented yet. Build and test results are NOT RUN; see [docs/evidence/STARTER_VERIFICATION.md](docs/evidence/STARTER_VERIFICATION.md).
