# Decisions

Purpose: what has been decided, what is still open and what is only assumed.
Update when: a decision is made, reversed or confirmed, or an assumption is proven or disproven.

| ID | Decision or question | Status | Rationale and alternatives | Source | Owner gate |
|---|---|---|---|---|---|
| D-001 | Implement in Python with only the standard library | confirmed | Smallest install and audit surface; alternative was a parsing library ([ADR 0001](adr/0001-plain-python-standard-library.md)) | owner | none |
| D-002 | Heading convention follows Keep a Changelog | proposed | Common, documented layout; confirm against real files in CLC-002 | assumption | owner confirms before CLC-003 |
| D-003 | Support auto-fix | deferred | Out of scope for the MVP | owner | none |

## Agent client and skill directory
Client(s) used by the owner: any agent that reads AGENTS.md. Task skill copy location: `.agents/skills/changelog-check-task/SKILL.md` (checker option `--skill-dir`).

## Optional documents added
None yet. Data model, interface, security, test and release notes fit in ARCHITECTURE.md and AGENTS.md for a tool this small.

## Assumptions to confirm
The heading convention (D-002). If it is wrong, the rule set in CLC-003 changes, not the parser.
