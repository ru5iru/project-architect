# Idea discovery and requirements refinement

## Conversation style

Start from the owner's actual idea. Give value before asking: restate the problem, propose a plausible MVP, note the most important trade-off and ask only the unresolved questions. Ask a small set per round, with clear alternatives and recommended defaults if helpful. Use the answers to advance the plan. A detailed product brief may need no questions. Never require an exhaustive form or re-ask confirmed preferences. Where the owner says “you decide”, record a delegated decision and rationale.

## Question bank (select, do not administer verbatim)

| Dimension | Example questions / decisions |
|---|---|
| Problem & users | Who has the problem? What do they do today? What outcome makes this useful? |
| Core workflow | What goes in, what happens, what comes out? What are 2–3 real use cases? |
| Platform | Web, mobile, desktop, CLI, library, service? Offline? Accessibility? Supported OS/browsers? |
| Scope | What must work in the first release? What is deliberately excluded? |
| Data | Formats, volume, sensitivity, retention/deletion/export, ownership, backup, sync? |
| Intelligence | Does it need AI or deterministic processing? Which changes need human review? |
| Identity & access | Personal, multi-user, roles, tenant isolation, authentication? |
| Integrations | External services, network limits, rate limits, contracts, fallbacks, credentials? |
| Operations | Local-only or hosted? Budget, availability, deployment, support, licensing? |
| Engineering | Existing code or new repo? Language preferences, team size, learning goals, CI environment? |
| Success & risk | What acceptance scenario proves value? Which technical unknown could invalidate the design? |

Consider domain-specific regulatory, safety, threat, and accessibility constraints only where relevant. Never assert compliance from a checklist. Do not request secrets, real credentials or unnecessary sensitive data.

## Decision ledger format

Use a compact table with ID, topic, decision/alternatives, status, rationale/evidence, owner input. Example:

| ID | Topic | Decision | Status | Rationale |
|---|---|---|---|---|
| D-001 | Platform | Local desktop or browser-only | Open | Browser feasibility affects distribution |
| D-002 | Data | No remote sync | Confirmed | Owner wants local persistence |
| D-003 | Compiler | Evaluate two implementations | Proposed | Dependency/license/offline uncertainties |

Carry the ledger forward. The final repository's `docs/DECISIONS.md` contains the consolidated state, open assumptions, named gates and deferred decisions. Use ADRs for significant decisions, not each trivial preference.

## Phase transition

Move to design once problem, core workflow, MVP boundaries, major platform/data constraints and material risks are understood. Provide conditional design when necessary. Ask for approval of major unresolved choices if useful; proceed without needless extra turns if the owner already requested generation from confirmed requirements. If the owner explicitly asks for planning only, do not create a repository until requested. If only an idea was given and interactive discovery is desired, stop with focused questions and continue when answered.
