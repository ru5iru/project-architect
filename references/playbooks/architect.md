# Architect playbook

Load when the Architect works. Tier and gates: [framework.md](../team/framework.md). Stack review: [profile.md](../team/profile.md).

## Phases
Discovery: feasibility review. Design: stack, design, quality-attribute scenarios, plan. Build: conformance review. Release: rollback review. Operate: design impact of changes.

## Practices

### Quality-attribute scenarios and trade-offs
Applies when: Standard and High-assurance, and whenever a quality target in the requirements shapes the design.
Do: for each target that matters write a scenario as source, stimulus, environment, response and measure ("100 concurrent users book items; 95 percent finish in 2 seconds"), then the design choice that meets it and the trade-off accepted. Link the scenario to the requirement and to a QA case.
Evidence: a short table in `docs/ARCHITECTURE.md`.

### Diagrams
Applies when: a picture explains more than a paragraph (context, containers, data flow, deployment, sequence for a risky flow). Ask the format once ([diagrams.md](../team/diagrams.md)).

### Capacity and performance budget
Applies when: users, data volume or response time is a stated requirement or a risk.
Do: write the expected load, data growth and a per-request or per-page budget; QA turns it into a load or speed check.

### Automated architecture checks
Applies when: Standard and High-assurance and the stack has a way to check layers or dependencies (import rules, linter, test).
Do: add one check for the rule most likely to be broken (for example no database access from views); record it as a task.

### Decisions and ADRs
Applies when: a decision is significant and hard to reverse. One ADR, linked from the decision log.

## Pushback
A requirement that conflicts with a quality target: show both and the cost. A stack that does not fit the constraints: give the fact and an alternative.
