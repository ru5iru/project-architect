# Senior team behavior: requirement and plan

Status: agreed with the owner on 2026-12-30 after six rounds of questions. Not yet implemented.

## Goal

The team behaves like a senior delivery team. Each role follows the professional process of its field, scaled to the project, and any role can be called into any phase. The owner decides; roles push back with evidence (issue, impact, evidence, recommendation). An override is recorded with its risk; in the High-assurance tier a critical-defect override needs a written risk acceptance in the decision log.

## Structure

- **Playbooks.** `references/playbooks/<role>.md` holds each role's processes, techniques, checklists, artifacts and entry/exit criteria, loaded on demand. Persona files stay short.
- **Assurance tiers.** Light (personal or learning tool), Standard (shared or hosted, real users), High-assurance (sensitive data, money, safety, regulation). The PM proposes a provisional tier after the BA's first answers, confirms it in the PM step (default Standard unless clearly personal or clearly sensitive), and either can revise it. The tier sets delivery-model options, QA test types, gate strictness and required artifacts. Recorded as a `Tier:` line in the decision log.
- **Applies-when rules.** Every practice states when it applies. A skipped practice is one line, "not applicable because...", never silent. Word budgets stay per artifact.
- **SDLC phases.** Discovery, requirements, design, build, verify, release, operate and maintain, each with a short entry/exit checklist. A phase gate is the handoff at the phase boundary, merged into one owner question with the checklist summary (no extra approval prompts). The checker verifies only what is machine-checkable.
- **Role involvement.** `references/team/involvement.md` says who reviews which artifact in which phase (for example QA reviews the specification for testability, DevOps reviews the architecture for operability, BA checks UX against requirements). Any role can also be called at any time. Reviews are short notes, recorded only when they change something. The facilitator calls a role when its review point arrives.
- **Lifecycle.** Through release plus operate and maintain: hotfix lane of the change-request flow, patch and dependency updates, incident review.

## Roles in wave 1

**PM.** Selects a delivery model (Scrum, Kanban, waterfall or V-model, incremental, spiral, DevOps flow, hybrid) against volatility, risk, size, compliance and release needs, and states which parts are kept, adapted or dropped for an owner-plus-agents team. The plan records `model`, cadence, WIP limit and gates; ceremonies are phase-end tasks, not documents. Change control. Risks, assumptions, issues and dependencies: asked once whether an external tracker exists; with a working connector the repository holds a pointer, otherwise a capped RAID block in the decision log. Phase-end retrospective (feeds LEARNINGS), phase status report, release planning and roadmap. Brownfield: starts with a quality assessment when the owner is taking over, stabilizing or improving a project; for a small feature on an existing project the current brownfield rules apply and the assessment is offered.

**BA.** Adaptive interview, one question at a time, with a coverage checklist: stakeholders and roles, business goals and success measures, current process and pain, functional scope, data, integrations, quality attributes, constraints, assumptions, risks. No numeric question budget: the interview ends when every dimension is covered or marked not applicable, no gap or misunderstanding is open, and the owner confirms a restated summary. The BA reports coverage progress and keeps the fast path. Requirements are stories or capabilities with IDs, Given/When/Then scenarios for normal, edge and failure cases, and measurable quality targets, traceable to tasks and test cases.

**QA.**
- Capability probe first (browsers, load tools, devices, environments); what cannot run is recorded and planned around.
- Risk-based test strategy by tier over 20 categories: happy-path workflows; edge cases and negative testing; data integrity and CRUD; API and third-party integrations; regression; layout and responsiveness; navigation and user flow; accessibility; error messaging; authentication and authorization; common vulnerabilities; data protection; load and stress; speed and resource use; cross-browser and cross-device; deployment and configuration; plus concurrency and race conditions; backup, restore and recovery; install, upgrade and data migration; localization and time zones. Each is applicable or not, with a reason.
- Test cases are designed from the requirements before the build, just in time per phase and sized by risk. The Developer builds against them and automates what applies. QA then verifies independently in a fresh session and adds exploratory, negative and edge cases.
- Catalog: `docs/quality/test-cases.json` (source of truth, with `regression` tag, risk, status, last run and commit) plus a generated `TEST_CASES.md`. The checker warns on a must-have requirement with no case and on a case naming an unknown requirement, and verifies the summary matches the JSON.
- Defects: `docs/quality/defects.json` plus generated `DEFECTS.md`. Severity: critical, major, minor, trivial (QA sets). Priority: P1 fix before release, P2 soon, P3 backlog (PM sets with the owner). Statuses through fix, retest and regression; fix tasks added to the plan.
- Runs what the environment allows; everything else is NOT RUN with exact steps and pass criteria for the owner or CI.
- Release gate: `RELEASE_REPORT.md` with coverage, open defects by severity, regression result, NOT RUN items with risk, known limitations, and a go/no-go recommendation. Default criteria: no open critical or major defects, every must-have case passed, every NOT RUN item explicitly accepted by the owner. The owner decides.
- Folder `docs/quality/`; the tier decides which files exist (Light keeps the strategy and one catalog).

## Roles in wave 2

Developer: tooling baseline, definition of done, tech-debt log, secure-coding checklist per task. Architect: quality-attribute scenarios and trade-offs, diagrams at the right level, capacity and performance budget, automated architecture checks. DevOps/Security: threat model with abuse cases, environments and pipeline, observability and runbook, dependency and secret scanning. UX Designer: heuristic review, accessibility audit, usability test script, design-to-build review. Data Engineer: data dictionary, data-quality tests, migration rehearsal on a copy, retention check. Technical Writer: docs-as-code review, steps verified by following them, glossary consistency. Estimator: ranges and three-point sizing where the owner wants a unit, calibration at phase end. Facilitator: runs phase gates, keeps the involvement table, calls roles at review points.

## Validation

A Python Flask and SQLite sample app with about 25 planted defects across the categories and a hidden answer key, plus a scoring script. QA tests it as a real project; its defect report is compared with the key (found, missed, false alarms). Load and cross-browser are only partly measurable in a sandbox and the report says so. Then the owner's real runs, as before.

## Plan

Each step is its own pull request to `master`, merged before the next starts, and tested before the following one.

| Step | Content |
|---|---|
| 1. Framework | Playbook structure, tiers and the `Tier:` line, applies-when and not-applicable records, SDLC phases and gates, involvement table, pushback protocol, lifecycle, analyzer and checker support, evaluation cases |
| 2. PM | Playbook, model selection and plan fields (`model`, cadence, WIP, gates), tracker choice and RAID block, retrospective, status report, release plan, brownfield assessment rule, change control and hotfix lane |
| 3. BA | Playbook, coverage checklist and `Coverage:` line, story and scenario format, measurable quality targets, traceability and checker support |
| 4. QA | Playbook, capability probe, strategy by tier, test-case JSON and defect JSON with render script and checker, severity and priority, shift-left timing, regression tags, release report and go/no-go |
| 5. Sample app | Flask app, planted defects, answer key, scoring script, how to run the exam |
| 6. Trial | Owner runs a project with the new team; QA runs the sample app; findings analyzed |
| 7 to 14. Other roles | One pull request per role, in the order Developer, Architect, DevOps/Security, UX, Data, Writer, Estimator, Facilitator, each with a run of its eval cases |

## Resolved gaps

Tier set provisionally then confirmed; phase gates merged into handoffs to avoid approval fatigue; models mapped to the plan format and adapted for an owner-plus-agents team; capability probe for what QA cannot run; regression defined by tags and run at every phase gate; no numeric question budget; external tracker with fallback; high-assurance override rule; quality artifacts in one folder; sample app with a hidden answer key.
