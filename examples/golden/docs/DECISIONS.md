# Decisions

Purpose: what has been decided and why, what is still open and what is only assumed, so a reader or a new session can continue without the conversation.
Update when: a decision is made, reversed or confirmed, a question opens or closes, or an assumption is proven or disproven.

Record decisions, not the conversation. A handoff, an approval or a process step is not a decision. One line each. Never record absolute local paths.

## Status
Mode: greenfield. Current role: Architect. Last settled: baseline generated and audited. Next: Developer on CLC-001. Open questions: 1.
Tier: Light (owner, D-001). Phase: build.
Profile: greenfield · no UI · data: files · users: owner · runs: local.
Security and privacy: not needed, a single-user tool that keeps the owner's own non-sensitive data on their machine.

## Decisions
| ID | Decision | Why, and the option rejected | By |
|---|---|---|---|
| D-001 | Implement in Python with only the standard library | Smallest install and audit surface; rejected a parsing library ([ADR 0001](adr/0001-plain-python-standard-library.md)) | owner |
| D-002 | Heading convention follows Keep a Changelog | Common, documented layout; confirm against real files in CLC-002 | assumption |
| D-003 | No auto-fix in the MVP | Out of scope for the first release | owner |

Only a significant, hard-to-reverse decision also gets an ADR in `docs/adr/`.

## Open questions
Does the real changelog layout match the assumed convention (D-002)? It blocks the rule set in CLC-003.

## Assumptions
The heading convention (D-002). If it is wrong, the rule set in CLC-003 changes, not the parser.

Never turn an assumption into a fact without the owner's confirmation or cited evidence.

## Agent client and skill directory
Client(s) used by the owner: any agent that reads AGENTS.md. Task skill copy: `.agents/skills/changelog-check-task/SKILL.md` (checker option `--skill-dir`).

## Optional documents added
None yet. Data model, interface, security, test and release notes fit in ARCHITECTURE.md and AGENTS.md for a tool this small.

## Sources
None needed; no external facts were relied on.
