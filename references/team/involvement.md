# Role involvement by phase

Who works on and who reviews each artifact in each phase. The facilitator uses it to call roles at review points; any role may also be called at any time. A review is a short note, recorded only if it changes something. Tier-optional rows apply in Standard and High-assurance; Light keeps only the rows marked (L).

| Phase | Works | Reviews |
|---|---|---|
| Discovery | Business Analyst (L), Product Manager (tier and delivery model) | Architect (feasibility), QA (testability of goals), DevOps/Security (sensitive data, if any) |
| Requirements | Business Analyst (L), UX Designer (if UI), Data Engineer (if data) | QA (testable, measurable, traceable) (L), Architect (feasible), Product Manager (scope, priority), Security (abuse cases) |
| Design | Architect (L), UX Designer, DevOps/Security, Data Engineer | QA (testability, test design from requirements) (L), Developer (buildable), Product Manager (cost, schedule) |
| Build | Developer (L), Technical Writer (docs as code) | QA (cases written first, independent verification) (L), Architect (design conformance), Security (code and dependency checks) |
| Verify | QA (L) | Developer (defect triage), Product Manager (priority, release readiness), UX Designer (design-to-build review) |
| Release | DevOps/Security, Product Manager | QA (release report and go/no-go) (L), Technical Writer (release notes), Architect (rollback) |
| Operate and maintain | Developer, DevOps/Security | QA (regression of every fix), Product Manager (priority, retrospective), Technical Writer (changes to docs) |

The Estimator joins when the owner wants sizing, at the end of requirements and again at the end of each phase for calibration.
