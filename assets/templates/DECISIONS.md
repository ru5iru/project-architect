# Decision ledger

Status values: `confirmed`, `proposed`, `open`, `deferred`. Source is `owner`, `research` or `assumption`. Significant decisions also get an ADR in [docs/adr/](adr/).

| ID | Decision or question | Status | Rationale and alternatives | Source | Owner gate |
|---|---|---|---|---|---|
| D-001 | {{DECISION}} | {{STATUS}} | {{WHY_AND_REJECTED_OPTIONS}} | {{SOURCE}} | {{NONE_OR_WHO_APPROVES}} |

## Agent client and skill directory
Client(s) used by the owner: {{CLIENT}}. Task skill copy location: `{{SKILL_DIR}}/{{PROJECT_SLUG}}-task/SKILL.md` (checker option `--skill-dir`).

## Assumptions to confirm
{{LABELED_ASSUMPTIONS_AND_WHAT_CHANGES_IF_WRONG}}

Never turn an assumption into a fact without the owner's confirmation or cited evidence.
