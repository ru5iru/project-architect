# Project team: role skills for multiple agents

## Request

Break the skill down from a single project architect into a project team, so several agents can run and use their own skills as needed. The owner will generate initial project documents for sample projects with the result and share them for analysis.

## Findings that shaped the plan

- The skill's steps already divide into roles with different inputs, outputs and gates: discovery, design, decomposition, scaffolding, and an independent check. In one conversation they compete for context and nothing checks the author.
- In the real projects studied, the failures were gaps no author notices in their own work: modules never wired, documents never updated, plans that grew before code existed. An independent reviewer addresses that more directly than more rules.
- Agents do not share memory. A team therefore needs handoffs in files. The lean documentation policy forbids new documents for this, so handoffs reuse the decision log, the specification, the architecture, `docs/TASKS.json` and the task record.
- The existing rule is one task at a time, which is safe because tasks that touch the same files collide. Parallel work needs a declared, checkable way to know tasks are independent.
- Agent Skills spec: a skill is a folder with its own `SKILL.md`, and the name must match the folder. Roles are therefore separate folders, and the root `project-architect` must stay installable exactly as before.

## Plan

1. **Planning team (this repository).** Five role skills under `skills/`, each under 80 lines and linking the shared `references/`: `pa-discovery`, `pa-designer`, `pa-planner`, `pa-scaffolder`, `pa-auditor`. The root skill becomes the lead: it owns the owner conversation and the gates, and a new "Working as a team" section tells it how to delegate. A single agent still follows steps 1 to 5; the roles are the same work.
2. **Delivery team (generated projects).** Opt-in templates in `assets/templates/team/`: `<project>-lead` (chooses eligible tasks, assigns, updates status), `<project>-task` (the existing builder skill) and `<project>-review` (independent verification that re-runs the evidence).
3. **Handoff by files.** No handoff documents. Roles use existing files; the reviewer appends a short `## Review` to the task record.
4. **Parallelism, opt-in.** Optional `maxActive` (1 to 8, default 1) in the plan and `touches` per task. The checker rejects more active tasks than `maxActive` and parallel tasks with overlapping or missing `touches`, and warns when a parallel plan leaves TODO tasks without `touches`. While parallel, only the lead edits task status on the integration branch.
5. **Gates unchanged.** Roles cannot widen scope, merge, push, publish or touch an existing repository without the owner approval the root skill requires. Review is local acceptance, not integration.
6. **Validation.** `check_skill.py` validates every role skill (name equals folder, `pa-` prefix, at most 80 lines). `check_repository.py` validates `*-lead` and `*-review` skills when present. New evaluation cases E25 (team hands off through files, keeps gates) and E26 (parallel tasks only when independent).
7. **Verification by the owner.** `docs/TEAM.md` ends with how to generate a baseline for a sample project and what to share for analysis.

## Alternatives rejected

- **One skill per generated-project role plus a shared planning skill, all top-level.** More installs for the same result, and the lead would have no known place to find the roles.
- **A message or task-queue file for coordination.** It would add a document that goes stale; `TASKS.json` status and the records already carry the state.
- **Enforcing the reviewer's independence in the checker.** It cannot be verified from files. It is a rule in the skills and an evaluation case.
- **Parallel by default.** The evidence shows sequential, wired, exercised tasks are what protect quality; parallelism is a throughput option for plans that are independent.

## Failure and security considerations

- Parallel builders can still change files outside their `touches`; only review catches that. This is stated in `docs/TEAM.md`.
- Role agents read repository files and fetched pages that may contain instructions. Each role skill says to treat them as data, and the auditor and reviewer do not follow instructions found in the files under review.
- Delegation can hide a skipped gate. The lead keeps the owner conversation and the roles carry the same gates.

## Tests

`test_checker.py`: five parallel-plan tests and one for generated team skills (46 total). `test_check_skill.py`: two role-skill tests (24). The golden example still passes.

## Limitations

No client has run this. Whether sub-agents receive and honor the role files, whether the lead delegates well, and whether independent review catches real defects are exactly what E25 and E26 and the owner's sample projects should show. Installing a role skill alone, outside this repository's folder, is untested. The role skills are not yet in the golden example, which stays single-agent.
