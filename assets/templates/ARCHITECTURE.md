# Architecture

Purpose: how the system is built and why, so a new reader can change it safely.
Update when: a component boundary, data shape, public interface or major trade-off changes.

## Summary
{{RECOMMENDED_ARCHITECTURE_IN_A_FEW_SENTENCES}}

## Components and boundaries
| Component | Responsibility | Depends on | Does not do |
|---|---|---|---|
| {{COMPONENT}} | {{RESPONSIBILITY}} | {{DEPENDENCIES}} | {{OUT_OF_SCOPE}} |

## Data and interfaces
{{WHAT_DATA_IS_STORED_AND_MOVED_AND_THE_ENTRY_POINTS_PEOPLE_OR_PROGRAMS_USE_INCLUDING_FAILURE_PATHS}}

## Trade-offs
| Choice | Chosen because | Simpler alternative | Revisit when |
|---|---|---|---|
| {{CHOICE}} | {{REASON}} | {{ALTERNATIVE}} | {{TRIGGER}} |

## Risks and unknowns
{{HIGHEST_RISK_ASSUMPTION_AND_THE_EARLY_TASK_THAT_TESTS_IT}}

<!-- Add sections only when they carry weight: Security and privacy (personal data, credentials, untrusted input), Deployment (non-obvious hosting), Testing approach (non-obvious). Split into docs/DATA_MODEL.md or docs/INTERFACE_CONTRACTS.md only when this file can no longer hold them clearly . Delete this comment. -->
