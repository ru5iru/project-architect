# Documentation policy

Generated documentation exists to help the next reader understand and change the project. It is not evidence that planning happened. A project with three accurate documents beats one with twenty documents nobody trusts.

## The purpose test

Write a document only if you can finish this sentence: "When a reader needs to ___, this is where they look." If the answer is "to see that we considered it", do not write the document. If a section would hold only template wording, "not applicable" or content that restates another file, leave it out.

## The core set

A new project starts with exactly these. Nothing else is required at the baseline.

| File | A reader opens it to | Update when |
|---|---|---|
| README.md | learn what this is, run it, and find everything else (it holds the documentation map) | setup, scope, status or the docs map changes |
| AGENTS.md | learn the rules and commands for working in the repo | a rule, command or convention changes |
| SKILL.md and its copy | run one task the project's way | the task procedure changes |
| docs/PROJECT_SPECIFICATION.md | learn what must be true: requirements and acceptance | scope or acceptance changes |
| docs/ARCHITECTURE.md | learn how it is built and why: components, data, interfaces, risks | a boundary, data shape or interface changes |
| docs/DECISIONS.md | learn what was decided, what is open and what is assumed | a decision is made, reversed or confirmed |
| docs/LEARNINGS.md | avoid relearning what earlier tasks found (at most 12 active one-line lessons, 400 words) | a task teaches something the next one needs; a lesson is promoted or retired |
| docs/TASKS.json | learn the plan and status | a task changes status or the plan is revised |
| docs/templates/ | start a task record or an ADR | never, normally |
| docs/evidence/ | see what a finished task did and how it was exercised | one record per started task |

Data model, interfaces and security notes are sections of ARCHITECTURE.md while they fit in a screen or two. Testing and git rules live in AGENTS.md. There is no separate roadmap: TASKS.json is the plan, and README.md names the phases in a few lines.

## Optional documents

Add one only when its trigger is true, say which trigger in the decision log, and keep it short. Templates are in `assets/templates/optional/`.

| Document | Trigger |
|---|---|
| docs/DATA_MODEL.md | more than a handful of entities, or a migration or retention rule that ARCHITECTURE.md cannot hold clearly |
| docs/INTERFACE_CONTRACTS.md | other programs or people consume a public API, file format or command, and they need exact shapes and errors |
| docs/SECURITY_PRIVACY.md | the project handles other people's data, credentials, money, or untrusted input beyond localhost. The owner's own notes on their own machine do not qualify |
| docs/TEST_STRATEGY.md | testing needs a non-obvious approach (hardware, long-running jobs, external services, performance targets) |
| docs/RELEASE.md | something will ship to users, with packaging, deployment or rollback steps that are not obvious |
| docs/THIRD_PARTY.md | the project is redistributed, or the owner has a license or compliance requirement. For a personal app a lockfile is the provenance; do not copy dependency license files into the repository |
| CONTRIBUTING.md, CHANGELOG.md | the project has outside contributors, or publishes releases |
| docs/adr/NNNN-*.md | one significant decision needs its context and alternatives kept; see below |

An ADR is for a decision that is expensive to reverse or that a new person will otherwise reverse by accident: architecture, data and security boundaries, public contracts, licenses, long-term dependencies. Everything smaller is a row in DECISIONS.md.

## Decisions, not conversations

`docs/DECISIONS.md` records what was decided, why, and which option was rejected, one line each, plus open questions, assumptions and a short status block for resuming. It does not record the questions asked, the owner's replies word for word, handoffs, approvals or process steps, and the specification has no interview section. The conversation itself is not a project document. Never record absolute local paths or personal identifiers.

## One home per fact

Every fact lives in exactly one file. Other files link to it. Requirements live in the specification, the plan in TASKS.json, decisions in DECISIONS.md, commands in AGENTS.md. A README that repeats the architecture, or an architecture document that repeats the requirements, will be wrong in one place within a week.

## Size and shape

Budgets, in words, enforced as warnings by the checker: README 600, AGENTS 700, specification 1000, architecture 1200, decisions 1200, UX 800, all core documents together 7000. A document over budget is carrying detail that tests, code or another file should hold, or repeated facts.

- Every document opens with a purpose line and an `Update when:` line. The checker warns when one is missing.
- Write for a reader who has read nothing else. Lead with the answer. Use a table only for a real comparison. Use a diagram only where it explains more than a paragraph.
- Aim for README under 150 lines, and each document under about 400 words per screen of content. When a document grows past a few screens, split by reader need, not by habit.
- Name unknowns once, in DECISIONS.md, with what would change if the assumption is wrong. Do not scatter hedges through every file.
- Do not pre-write documents for code that does not exist. A document describes what is decided or built; it does not rehearse it.

## Documentation work belongs to the task that causes it

- Do not plan a task whose only deliverable is a document, other than the first-pass specification and architecture, which come from discovery. Write each document inside the task that makes it true: the task that adds the table updates the data model, the task that adds the endpoint updates the contract.
- A task changes a document when the change makes a sentence in it false or leaves a reader unable to find something that now exists. It does not change a document to show it ran.
- Use `kind: docs` only for a user-facing deliverable such as a manual or a migration guide, and give it a surface a reader reaches.

## Keeping documents true

- The task record's "Documents affected" section lists the design documents the task made inaccurate and what was updated, or says why none. It does not list changed code files.
- The check `scripts/check_doc_freshness.py` is a heuristic that finds documents that Git shows lagging behind the code they name. A document written ahead of the code it describes will be flagged until the code lands; treat that as a prompt to look, not as an error.
- When a document is wrong and nobody will fix it soon, delete the wrong part. Missing information is better than false information.
- Retire documents that have no reader. Say so in DECISIONS.md and remove the file, rather than leaving it to rot.

## Task records

A record is the acceptance evidence for one task, written for the reviewer and for whoever debugs this area later. It is short: usually under 300 words, seldom over 500. It states what changed, how it was exercised and what is left. It does not teach general engineering. A real decision, risk or lesson goes in when the task produced one; there is no section for "best practices followed" or "design patterns used", because naming a pattern that was not needed helps no one. Blocked and research tasks get a record that says what was tried and what unblocks them.
