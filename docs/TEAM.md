# Working as a team

When you describe a rough idea, Project Architect acts as a project team you talk to, not a single planner. One agent speaks as each role in turn, labels every message with the role, and asks you one question at a time. Nothing is built until you have approved the refined requirements, the stack and the design.

Nothing here has been run on a real client yet; see [COMPATIBILITY.md](COMPATIBILITY.md).

## The roles

| Role | Skill | Owns |
|---|---|---|
| Facilitator | `project-architect` (root) | Intake, who speaks next, gates, keeping your answers on record, resuming |
| Business Analyst | [pa-business-analyst](../skills/pa-business-analyst/SKILL.md) | The interview and the refined requirements; business diagrams on request |
| Product Manager | [pa-product-manager](../skills/pa-product-manager/SKILL.md) | MVP, non-goals, phases, success measures |
| Architect | [pa-architect](../skills/pa-architect/SKILL.md) | Stack and design discussion, task plan, the initial repository; system diagrams on request |
| UI/UX Designer | [pa-ux-designer](../skills/pa-ux-designer/SKILL.md) | Design conversation, flows, screens, design system and palette (contrast checked), states, and wireframes or an HTML prototype when you want them, for projects with a UI |
| Developer | [pa-developer](../skills/pa-developer/SKILL.md) | One task at a time, using a stack skill you name |
| QA/Tester | [pa-qa](../skills/pa-qa/SKILL.md) | Acceptance with you, baseline audit, independent task review |
| DevOps/Security | [pa-devops-security](../skills/pa-devops-security/SKILL.md) | Security and deployment, only when triggered or called |
| Data Engineer | [pa-data-engineer](../skills/pa-data-engineer/SKILL.md) | Entities, lifecycle, migrations, imports and reports, only when the project has real data or is called |
| Technical Writer | [pa-tech-writer](../skills/pa-tech-writer/SKILL.md) | User, operator and API guides written from the running product, only when others will use it or when called |
| Estimator | [pa-estimator](../skills/pa-estimator/SKILL.md) | S, M or L size per task with its basis, only when you ask or a plan needs sizing |

Methods per role are in [techniques.md](../references/team/techniques.md), and each role's working practices are in its playbook in [references/playbooks/](../references/playbooks/README.md), loaded when that role works.

The Product Manager proposes an assurance tier (Light, Standard, High-assurance) after the Business Analyst's first answers, and you confirm it. The tier sets how much testing, review and documentation the project gets; the team moves through discovery, requirements, design, build, verify, release and operate and maintain, with one approval question at each boundary. A role that disagrees says so once with evidence and you decide; an override is recorded with its risk. See [framework.md](../references/team/framework.md).

There are no fixed project types. After your first answers the Business Analyst records a one-line profile (new or existing, UI, data, users, hosting), and the roles above join from it. The Architect always reviews the stack with you: your own choice is confirmed and challenged once, an unnamed stack is proposed with options, and an existing repository keeps its stack. Later changes follow a change-request flow, and `scripts/project_status.py` shows where a project stands.

## How a session goes

1. **Intake.** You give the idea. The facilitator creates the project folder, asks which roles to use and which external skills each should use.
2. **Business Analyst** interviews you.
3. **Product Manager** agrees the MVP and the order of phases.
4. **QA** agrees acceptance criteria with you.
5. **Architect** discusses the stack and design with you, option by option. DevOps/Security joins if the project handles other people's data, credentials, payments, untrusted input beyond localhost or a real deployment.
6. **UX Designer** discusses flows, layouts, the design system and the color palette with you (and uses a design skill you name), offers wireframes where words are not enough in the fidelity and format you choose, and revises screen by screen until you approve, for projects with a UI. Your own designs are reproduced exactly.
7. **Architect** plans the tasks and creates the lean repository. A fresh QA agent audits it.
8. **Developer and QA** then work task by task. The Developer asks only about real design choices. QA reviews each task as a separate agent. You accept.

You approve every handoff, and you can call any role at any time. If its inputs are missing it says what is unsettled and asks whether to continue on assumptions, which it records as open.

## How questions look

One at a time, each with why it matters, a recommended answer, the alternatives and room for your own answer. The next question depends on your last answer. The roles stop asking when the open items no longer change scope, design, cost or risk. The full rules are in [protocol.md](../references/team/protocol.md).

## Memory, files and resuming

Your answers are written to `docs/DECISIONS.md` and the draft `docs/PROJECT_SPECIFICATION.md` after each answer, so a new session reads them and continues. Roles add no other documents, except `docs/UX.md` on a UI project and optional documents on the triggers in the [documentation policy](../references/documentation-policy.md).

## External skills

Name a skill for a role at intake or later ("developer, use drupal-developer"). It is recorded per role in the project's `AGENTS.md`. The role uses it if it is installed, and says plainly if it is not. It never describes a skill it has not read.

## Diagrams

A role asks which format (Mermaid, PlantUML, ASCII, image, whiteboard, chat only) and where it lives, once per project, and records the answer. See [diagrams.md](../references/team/diagrams.md).

## Independence and parallel work

QA's baseline audit and task reviews run as a separate agent or a fresh session, because the persona in your conversation shares the Developer's context. Several developers at once is off by default: the plan sets `maxActive` and each task lists `touches`, and the checker rejects overlapping parallel tasks. It cannot tell whether a developer stayed inside `touches`; review does. Use the `-lead` and `-review` skills from `assets/templates/team/` for that case.

## Using it

Say what you want to build: `Use the project-architect skill. I want to build <rough idea>.` Chat-only clients can run the same conversation; they produce the files as text. To continue in a later session, open the project folder and say `Use the project-architect skill and resume.`

## Trial mode

While the skill is being tested, every session writes a full journal to `trial-log/` in the project: each question as shown, your answer word for word, decisions, handoffs, commands and results, and every place the skill's own rules were unclear or not followed. Say "trial mode off" to stop it. Do not type secrets while it is on. `python scripts/analyze_trial.py <project>` turns the journal and the documents into a report. See [trial-log.md](../references/team/trial-log.md).

## Try it and share the output

Run the conversation for a project of your choice up to the baseline repository, then share the whole project folder including `trial-log/`, and where roles went wrong. Look for questions that were really a list, recommendations that were not real, assumptions not recorded, roles speaking out of turn, files nobody would open, and handoffs that lost an answer.
