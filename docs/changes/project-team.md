# Project team: conversational role personas

## Request

Act as a project team (business analyst, architect, product manager, UI/UX designer, developer, QA and others). When the owner gives a rough idea, the business analyst interviews the owner and refines the requirements before anything is built. Questions carry a recommendation, other suggestions and room for the owner's answer, and each depends on the last answer. The architect then discusses the stack with the owner and creates the repository. Diagrams are drawn when needed, in a format the owner chooses. Roles can use external skills the owner names, such as an installed Drupal developer skill.

## Decisions agreed with the owner

- **Runtime:** personas in one conversation, each message labeled with the role. Separate agents only where independence matters (QA).
- **Roster:** Business Analyst, Product Manager, Architect, UI/UX Designer, Developer, QA/Tester, DevOps/Security, plus the root skill as facilitator.
- **Interview:** one adaptive question at a time with why it matters, a recommendation, alternatives and a free-text slot.
- **Gates:** the owner approves every handoff and may jump to any role. A role missing its inputs asks whether to continue on assumptions, recorded as open.
- **DevOps/Security:** only on triggers (personal data, logins, payments, network input, real deployment) or when called.
- **Outputs:** existing files (specification, architecture, decision log, TASKS.json). `docs/UX.md` is added only on UI projects. No file per role.
- **Diagrams:** the format is asked once per project, remembered in the decision log and asked again only when the purpose differs.
- **Delivery:** the Developer asks only about real design choices. QA reviews tasks as a separate agent or fresh session.
- **Other modes** (feature, existing repository, audit, modernization): same team and gates, different first role.
- **External skills:** the owner names them per role; the role uses one if it is available and says so if not. Recorded in the project's `AGENTS.md`.
- **Memory:** the project folder and `docs/DECISIONS.md` are created at the first answer and updated after every answer, so a new session resumes.
- **Parallel developers:** kept (`maxActive`, `touches`) but off by default and out of the main flow.
- **Earlier pipeline roles** (discovery, designer, planner, scaffolder, auditor) are replaced; they were unreleased.

## Implementation

- `skills/`: seven role skills (`pa-business-analyst`, `pa-product-manager`, `pa-architect`, `pa-ux-designer`, `pa-developer`, `pa-qa`, `pa-devops-security`), each under 120 lines.
- `references/team/`: `protocol.md` (persona rules, question format, recording, gates, external skills), `handoffs.md` (order, handoff, jumping, triggers, resuming, independent QA), `diagrams.md` (format menu), `techniques.md` (methods per role).
- `SKILL.md`: section 4 turns the root skill into the facilitator; steps 1 and 2 point to the interview and the architect discussion.
- Templates: team section in the generated `AGENTS.md` (roles, external skills, diagram format), external-skill line in the task skill, optional `docs/UX.md`, the lead and review templates relabeled (parallel only, QA review).
- Checks: `check_skill.py` requires the seven roles, validates each (name equals folder, `pa-` prefix, at most 120 lines). `check_repository.py` still validates `-lead` and `-review` skills when present, and parallel plans.
- Evaluation: E25 (adaptive interview), E26 (parallel tasks), E27 (handoffs and jumping), E28 (diagram format), E29 (external skill). All NOT RUN.
- Docs: `docs/TEAM.md` rewritten, a team prompt added to `docs/PROMPTS.md`, README updated.

## Alternatives rejected

- Separate background agents per role: they cannot ask the owner questions mid-work.
- A file per role: brings back the document bulk the previous change removed.
- Strict order: frustrating when the owner already knows their stack.

## Failure and security considerations

- A persona can drift out of role or answer for a role not called. The label rule and E27 target this.
- An external skill is instructions from a source the owner chose. The protocol says it never overrides the gates, and a missing skill is reported, never imagined.
- Recommendations can bias the owner. The protocol requires honest alternatives and labels recommendations as such.
- Facts in recommendations (versions, prices, licenses) must be verified from official sources or marked unverified.

## Tests

`test_checker.py` 46, `test_check_skill.py` 24 (role skills, count 7), `test_check_doc_freshness.py` 6. The golden example passes without warnings.

## Limitations

No client has run this. Whether one agent can hold seven personas without drifting, whether the question format survives a chat-only client, and whether the interview ends at the right time are for E25 to E29 and the owner's sample projects to show. The role skills are untested when installed on their own. Resume depends on the owner opening the project folder.
