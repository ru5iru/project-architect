# Generated repository anatomy

Every new project is tailored to its requirements and stack. The planning skill's output contract is [repository-contract.md](../references/repository-contract.md), not the folder layout of this skill repository.

| Artifact | Why it exists |
| --- | --- |
| README.md, AGENTS.md, SKILL.md | Entry point, mandatory rules, one-task workflow |
| .agents/skills/<project>-task/SKILL.md | Discoverable copy of the generated task skill |
| docs/PROJECT_SPECIFICATION.md, DECISIONS.md | Requirements and decision ledger |
| docs/ARCHITECTURE.md, DATA_MODEL.md, INTERFACE_CONTRACTS.md | Technical design and boundaries |
| docs/IMPLEMENTATION_ROADMAP.md, TASKS.json | Human- and machine-readable dependency-ordered plan |
| docs/DEVELOPMENT_WORKFLOW.md, GIT_WORKFLOW.md, ENGINEERING_STANDARDS.md | Daily engineering rules |
| docs/SECURITY_PRIVACY.md, TEST_STRATEGY.md, THIRD_PARTY.md, RELEASE.md | Risk, verification, dependencies, delivery |
| docs/templates/TASK_RECORD.md, ADR.md | Reusable learning and decision templates |
| docs/evidence/ | Baseline verification and per-task technical learning |
| tools/, tests/, source and CI | Stack-specific scaffold and checks |

The canonical backlog contains project requirements, task IDs, dependencies, deliverables, acceptance checks, verification steps, gates and status. All tasks begin TODO; feasibility experiments and dependency locking are early tasks when appropriate.

Each task record explains actual implementation, why decisions were made, alternatives, relevant practices and patterns, security and failure handling, test evidence, lessons, limitations and handoff. Do not invent a pattern or mitigation just to fill a heading. See [the task record template](../assets/templates/TASK_RECORD.md) and [engineering policy](../references/engineering-policy.md).

Run the generated repository's documented checks; optionally use the supplied structural checker as described in the [README](../README.md). The generated project's own workflow takes precedence for its stack-specific procedures.

## Existing-project adoption

A brownfield adoption is an approved change to the existing repository, not a new generated project. Preserve source, history, existing docs and tracker; merge only agreed files and do not retroactively invent DONE tasks. Canonical adoption adds `CURRENT_STATE.md`, `REPOSITORY_ANALYSIS.md`, `GAP_ANALYSIS.md` and `BASELINE_VERIFICATION.md` under docs. Separate as-is/to-be architecture, technical-debt, migration, compatibility and rollback documents are conditional. The ordinary checker remains backward-compatible; adopted canonical plans use `--brownfield` and planning-only revisions may compare `--previous-plan`. See [existing project guide](EXISTING_PROJECT_GUIDE.md) and [contract](../references/brownfield-contract.md).
