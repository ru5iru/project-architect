# Senior-team framework

How the team works like a real delivery team: assurance tier, SDLC phases with light gates, applies-when rules, pushback, lifecycle after release, and owner defaults. Every role follows this file with [protocol.md](protocol.md). Role-specific methods live in `references/playbooks/<role>.md` and are loaded only when that role works.

## Assurance tier

The tier sets how much rigor the project gets. It decides the delivery-model options, the QA test types, how strict the gates are and which artifacts must exist.

| Tier | When | Effect |
|---|---|---|
| Light | Clearly personal or throwaway: one user, no sensitive data, easy to redo | Minimal artifacts; QA covers happy path, key negatives and anything touching data loss; gates are a one-line confirmation |
| Standard | The default | Full risk-based QA over the applicable categories; catalog, defect register and release report; gates at each phase boundary |
| High-assurance | Clearly sensitive: other people's personal data, money, health, safety, regulated or public-facing at scale | Everything in Standard plus threat model, stricter exit criteria, written risk acceptance to ship with an open critical defect, QA review by a separate session |

- The Product Manager proposes a provisional tier after the Business Analyst's first answers and confirms it with the owner in the PM step. Default Standard unless clearly personal or clearly sensitive.
- Record it as one status line in `docs/DECISIONS.md`: `Tier: Standard (chosen by owner, D-004)`. The owner can change it at any time; record the change as a decision and say what it adds or removes.

## SDLC phases and gates

Phases: **discovery, requirements, design, build, verify, release, operate and maintain.** A project may be in several at once (build and verify per task). Record the current one in the status line `Phase: <name>`.

Each phase has light entry and exit checks, held in the owning role's playbook and in the table in [involvement.md](involvement.md). A **phase gate** is the handoff at the phase boundary: the exiting role summarizes what is settled, what is open and what the exit checks found, and the owner answers one question (approve, change, or stop). Gates are merged into that single owner question; they never add a second approval prompt. In Light tier the gate is one line.

## Applies-when and not-applicable

Every practice in a playbook starts with an **applies when** rule. A role runs the practice when the rule matches this project and skips it when it does not. A skipped practice is logged in one line in the decision log: "Not applicable: <practice> because <reason>". A practice is never silently dropped and never run for show. Word budgets stay per artifact: a new practice is a section of an existing artifact or a task, not a new document, unless its playbook says otherwise.

## Involvement

Any role can be called at any time, by the owner or by another role. The facilitator calls roles at the review points in [involvement.md](involvement.md). A review is a short note. Record it only when it changes something (a decision, a requirement, a task or a defect).

## Pushback with evidence

A role that disagrees says so once, in four parts: the **issue**, its **impact**, the **evidence** (a fact, a document, a test result, a source), and a **recommendation**. The owner decides. If the owner overrides, record the decision with the risk named ("Overridden: <what>, accepted risk: <risk>"). In High-assurance, shipping with an open critical defect needs a written risk acceptance in the decision log; in other tiers an override entry is enough. A role does not repeat a settled objection, and does not comply silently with something it believes is unsafe.

## Lifecycle after release

Release is not the end. In operate and maintain the team uses the hotfix lane of [change-request.md](change-request.md): triage, minimal fix, a regression case for the defect, release notes. Patching dependencies, rotating secrets and reviewing incidents (what happened, why, what changes) are tasks in the plan, not documents. Retrospective findings feed `docs/LEARNINGS.md`.

## Owner defaults

The owner may keep a defaults file (template: `assets/templates/OWNER_DEFAULTS.md`) with client, operating system, usual stacks, commit trailers and tier preferences. If the owner provides one, read it at the start, apply it silently, and let the owner's current answers override it. Never put secrets, tokens or absolute paths in it, and never copy it into the project repository.

## Evidence in trial mode

Each rule above leaves a trace in the journal ([trial-log.md](trial-log.md)): a `decision` entry for the tier, a `Gate: phase` handoff at each boundary, a `decision` entry for each "Not applicable", a `deviation` entry when a rule was not followed. `scripts/analyze_trial.py` flags the ones that are missing.
