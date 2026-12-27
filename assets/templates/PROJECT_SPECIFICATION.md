# Project specification

Purpose: what must be true for the project to count as done, with observable acceptance.
Update when: scope or an acceptance criterion changes. Never renumber IDs.

## Problem and outcome
{{PROBLEM_USERS_AND_DESIRED_OUTCOME}}

## Personas and scenarios
| Persona | Goal | Key scenario |
|---|---|---|
| {{PERSONA}} | {{GOAL}} | {{SCENARIO}} |

## Functional requirements
Stable IDs; never renumber after development starts. `release` is `MVP` or `LATER`, matching [TASKS.json](TASKS.json).

| ID | Requirement | Release | Measurable acceptance |
|---|---|---|---|
| FR-001 | {{BEHAVIOR}} | MVP | {{OBSERVABLE_CRITERION}} |

## Nonfunctional requirements
Thresholds below are hypotheses until the owner approves them and they are measured. Do not invent benchmarks.

| ID | Requirement | Release | Measurable acceptance |
|---|---|---|---|
| NFR-001 | {{QUALITY_ATTRIBUTE}} | MVP | {{HOW_IT_IS_MEASURED}} |

## MVP boundary and non-goals
- MVP includes: {{MVP}}
- Explicit non-goals: {{NON_GOALS}}

## Constraints and assumptions
{{CONSTRAINTS_AND_LABELED_ASSUMPTIONS}}

Keep it as short as the project allows. A small utility needs the problem, a few requirements with observable acceptance, and the non-goals. Drop empty tables.
