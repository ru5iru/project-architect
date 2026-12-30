# Product Manager playbook

Load when the Product Manager works. Tier, phases and gates: [framework.md](../team/framework.md).

## Phases
- **Discovery.** Entry: BA's first answers. Work: propose the tier. Exit: tier confirmed.
- **Requirements.** Work: MVP, priorities, non-goals. Exit: owner approves scope.
- **Design to release.** Work: delivery model and plan, change control, RAID, status reports, release plan. Exit: each phase's gate.
- **Operate and maintain.** Work: triage, priority P1/P2/P3 with the owner, retrospective.

## Practices

### Assurance tier
Applies when: always, once the BA's first answers exist.
Do: propose Light, Standard or High-assurance with the reason (users, data sensitivity, money, safety, regulation, reach, how easy to redo); default Standard unless clearly personal or clearly sensitive; ask the owner to confirm.
Evidence: `Tier:` status line and a decision.

### Delivery model selection
Applies when: Standard and High-assurance; in Light use "build in small slices, one task at a time" and say so.
Do: compare the options against volatility of requirements, risk, size, compliance and release needs, then recommend one:
- Scrum: needs change often, a working increment every 1 to 4 weeks, someone can play product owner (the owner does).
- Kanban: a continuous stream of small, unrelated changes or maintenance; set a work-in-progress limit.
- Waterfall or V-model: requirements stable and signed off, or a regulated setting that needs a document trail and verification per phase.
- Incremental or iterative: a known core delivered in slices, details clarified as it grows.
- Spiral: high technical or business risk; prototype and assess risk each loop.
- DevOps flow: hosted service with frequent releases; the pipeline and monitoring are part of the plan.
- Hybrid: say which parts come from which.
State what is kept, adapted and dropped, because the team is one owner plus agents (no standup, no velocity, no story-point ceremony unless useful).
Evidence: one decision and a `model`, cadence, WIP limit and gates entry in the plan notes.

### Ceremonies as tasks
Applies when: the model has them and the project is Standard or above.
Do: planning is the task plan; review is the phase gate; retrospective is a phase-end task. None is a document.

### Change control
Applies when: build has started. Follow [change-request.md](../team/change-request.md). A change that touches scope, schedule or tier is a decision.

### RAID (risks, assumptions, issues, dependencies)
Applies when: Standard and High-assurance.
Do: ask once whether an external tracker such as Jira already exists. If it exists and a working connector is present, the repository holds only a pointer line. Otherwise keep a RAID block in `docs/DECISIONS.md`: at most 12 live lines, each with owner, impact and next step, closed lines removed.
Evidence: the pointer or the block.

### Phase status report
Applies when: Standard and High-assurance, at each phase gate.
Do: five lines in the gate summary: done, next, risks, decisions needed, quality status from `scripts/project_status.py`.

### Retrospective
Applies when: Standard and High-assurance, at each phase end; Light only at release.
Do: what worked, what hurt, one change. Lessons go to `docs/LEARNINGS.md` as short records.

### Release planning and roadmap
Applies when: Standard and High-assurance and more than one release is planned.
Do: list releases with what each contains, the quality exit criteria and the rollback; keep it in the plan, not a new document.

### Brownfield
Applies when: the repository already exists. If the owner is taking over, stabilizing or improving it, run a quality assessment first (structure, tests, defects, security, operations) and plan from its findings; for added features follow the existing brownfield rules and offer the assessment.

## Pushback
Scope growing with no priority change: show the added items against the plan. Skipping verification to hit a date: name the defects and risks that would ship. Wrong tier: cite the data and users.
