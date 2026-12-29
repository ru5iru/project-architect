# Generated repository anatomy

Every new project is tailored to its requirements and stack. The planning skill's output contract is [repository-contract.md](../references/repository-contract.md), not the folder layout of this skill repository.

| Artifact | Why it exists |
| --- | --- |
| README.md, AGENTS.md, SKILL.md | Entry point, mandatory rules, one-task workflow |
| .agents/skills/<project>-task/SKILL.md | Discoverable copy of the generated task skill |
| docs/PROJECT_SPECIFICATION.md, DECISIONS.md | Requirements; decisions, open questions and assumptions |
| docs/LEARNINGS.md | Short lessons the task skill reads before and adds to after each task; recurring ones are proposed to the owner as rules |
| docs/ARCHITECTURE.md | How it is built and why, including data, interfaces and risks |
| docs/TASKS.json | The dependency-ordered plan and status (there is no separate roadmap) |
| docs/templates/TASK_RECORD.md, ADR.md | Short task record; decision record |
| docs/evidence/ | Baseline verification and one short record per started task |
| tools/, tests/, source and CI | Stack-specific scaffold and checks |

The canonical backlog contains project requirements, task IDs, dependencies, deliverables, acceptance checks, verification steps, gates and status. All tasks begin TODO; feasibility experiments and dependency locking are early tasks when appropriate.

Each task record is short: what changed, how it was exercised, stand-ins, documents updated, and a real decision or risk if there was one. Optional documents (data model, interface contracts, security, test strategy, release, third-party) appear only when their trigger is true. See the [documentation policy](../references/documentation-policy.md). See [the task record template](../assets/templates/TASK_RECORD.md) and [engineering policy](../references/engineering-policy.md).

Run the generated repository's documented checks; optionally use the supplied structural checker as described in the [README](../README.md). The generated project's own workflow takes precedence for its stack-specific procedures.

## Existing-project adoption

A brownfield adoption is an approved change to the existing repository, not a new generated project. Preserve source, history, existing docs and tracker; merge only agreed files and do not retroactively invent DONE tasks. Canonical adoption adds `CURRENT_STATE.md`, `REPOSITORY_ANALYSIS.md`, `GAP_ANALYSIS.md` and `BASELINE_VERIFICATION.md` under docs. Separate as-is/to-be architecture, technical-debt, migration, compatibility and rollback documents are conditional. The ordinary checker remains backward-compatible; adopted canonical plans use `--brownfield` and planning-only revisions may compare `--previous-plan`. See [existing project guide](EXISTING_PROJECT_GUIDE.md) and [contract](../references/brownfield-contract.md).
