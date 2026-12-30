# Decisions

Purpose: what has been decided and why, what is still open and what is only assumed, so a reader or a new session can continue without the conversation.
Update when: a decision is made, reversed or confirmed, a question opens or closes, or an assumption is proven or disproven.

Record decisions, not the conversation. A handoff, an approval or a process step is not a decision. One line each. Never record absolute local paths.

## Status
Mode: {{MODE}}. Current role: {{ROLE}}. Last settled: {{LAST_SETTLED_ITEM}}. Next: {{NEXT_ROLE_OR_TASK}}. Open questions: {{COUNT}}.
Profile: {{GREENFIELD_OR_EXISTING}} · {{UI_OR_NO_UI}} · data: {{NONE_FILES_DATABASE_ANALYTICS}} · users: {{OWNER_TEAM_PUBLIC}} · runs: {{LOCAL_OR_HOSTED}}.
Tier: {{LIGHT_STANDARD_OR_HIGH_ASSURANCE}} ({{WHO_CHOSE_AND_D_NNN}}). Phase: {{DISCOVERY_REQUIREMENTS_DESIGN_BUILD_VERIFY_RELEASE_OR_OPERATE}}.
Security and privacy: {{RAISED_ON_D_NNN_OR_NOT_NEEDED_AND_WHY}}.

## Decisions
| ID | Decision | Why, and the option rejected | By |
|---|---|---|---|
| D-001 | {{DECISION}} | {{WHY_AND_REJECTED_OPTION}} | {{owner, research or assumption}} |

Only a significant, hard-to-reverse decision also gets an ADR in `docs/adr/`.

## Open questions
{{NONE_OR_QUESTION_AND_WHAT_IT_BLOCKS}}

## Assumptions
{{LABELED_ASSUMPTIONS_AND_WHAT_CHANGES_IF_WRONG}}

Never turn an assumption into a fact without the owner's confirmation or cited evidence.

## Agent client and skill directory
Client(s) used by the owner: {{CLIENT}}. Task skill copy: `{{SKILL_DIR}}/{{PROJECT_SLUG}}-task/SKILL.md` (checker option `--skill-dir`).

## Optional documents added
{{NONE_YET_OR_DOCUMENT_AND_THE_TRIGGER_THAT_JUSTIFIES_IT}}

## Sources
{{ONE_LINE_PER_SOURCE_LINK_DATE_AND_WHAT_IT_SUPPORTS_OR_NONE}}
