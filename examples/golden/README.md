> **Illustrative sample.** This is a small generated repository for a fictional project, kept to show the expected structure and level of detail. It is not a real project and none of its claims are real evidence.

# Changelog Check

A command-line tool that checks that a project's CHANGELOG.md follows a consistent heading structure and reports violations with line numbers, so release notes stay reviewable.

Purpose: the front door. What this is, how to run it, where everything else is.
Update when: setup, scope, status or the documentation map changes.

**Status:** pre-development. No task is implemented yet; the plan is [docs/TASKS.json](docs/TASKS.json).

## Scope
- MVP: parse a Markdown changelog, report heading violations with line numbers, exit non-zero on violations.
- Not doing: fixing files automatically, formats other than Markdown, network access.

## Run it
Prerequisites: Python 3.9 or newer.

| Purpose | Command |
|---|---|
| Check the plan and records | `python tools/check_repository.py . --baseline` |
| Tests | Not yet available; created by CLC-001 |

The check script is copied from the skill's `scripts/` directory when a real project is generated. This sample omits it; the skill's CI validates the sample with that script directly. Build and test results are NOT RUN; see [docs/evidence/STARTER_VERIFICATION.md](docs/evidence/STARTER_VERIFICATION.md).

## Where things are
| To learn | Read |
|---|---|
| What must be true | [docs/PROJECT_SPECIFICATION.md](docs/PROJECT_SPECIFICATION.md) |
| How it is built and why | [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) |
| What is decided, open or assumed | [docs/DECISIONS.md](docs/DECISIONS.md) |
| What earlier tasks taught | [docs/LEARNINGS.md](docs/LEARNINGS.md) |
| The plan and task status | [docs/TASKS.json](docs/TASKS.json) |
| How to work here | [AGENTS.md](AGENTS.md) |
| What a finished task did | `docs/evidence/<ID>.md` |

## Phases
1. Foundation: layout and test runner.
2. Reporting: parse headings, report violations and the exit status, and document usage.

## First task
CLC-001 Set up project layout and test runner.
