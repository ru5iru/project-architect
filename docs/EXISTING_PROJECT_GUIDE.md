# Use Project Architect on an existing repository

Version 1.1 adds explicit brownfield, feature planning, engineering audit, modernization and replanning workflows alongside the original greenfield workflow. Install the skill using [INSTALLATION.md](INSTALLATION.md). Run your agent from the intended target repository, not the skill's own repository. If using a file-enabled chat instead of a local coding agent, provide only the necessary authorized files and indicate whether the snapshot is partial; never upload secrets.

## 1. Identify the target and choose a goal

Open the existing repository in the agent and check its working-tree state. No need to move files, create a fresh repo or reinitialize Git. Specify the target path/module if ambiguous. Select the goal from the [README prompts](../README.md#existing-project-scenarios): adoption, feature planning, audit, modernization, or revision of an existing plan. The agent should infer the mode from your goal; no special command-line flag is required to select a skill mode.

## 2. Inspect and refine, without edits

Ask the agent to read applicable repository instructions, manifests/lockfiles, docs, tracker, architecture, source, tests and CI configuration. It should report the inspected revision and dirty state, as-is architecture, implemented/partial/absent/unknown features, risk findings and questions about your desired outcomes. Review proposed scope and alternatives before deciding. Do not authorize unknown scripts, production calls or dependency installs as part of discovery. Safe baseline checks may be run only when authorized; skipped checks are NOT RUN.

## 3. Approve a plan, then approve the adoption diff separately

Expect a gap/impact analysis and a granular task plan with acceptance criteria, dependencies and risk gates. For feature planning, audit and modernization, a report may be sufficient. If you want documentation added to the repository, first review exact proposed file changes, merge strategy, tracker handling and accepted integration branch. Then use this prompt:

```text
$project-architect
I approve the documentation and planning changes you proposed for this
existing repository. Apply only those changes on a short-lived branch
from the agreed accepted base. Preserve product code and behavior, Git
history, existing user changes, tests, CI, tracker IDs and evidence.
Do not install dependencies or run unsafe commands. Run the safe checks
we agreed on and compare with the recorded baseline. Prepare a local
Conventional Commit; local task/plan commits are authorized. Do not push,
open a PR or merge. Stop and show the diff and evidence for review.
```

If the proposal is not approved or conflicts with existing instructions or dirty changes, stop before editing. No automatic overwrites of AGENTS.md, README, SKILL.md, tracker, CI or tests. If another tracker is already canonical, preserve it; approve any adapter or migration explicitly. Do not treat absence of Project Architect files as a software defect.

## 4. Understand adopted documentation

The adoption contract adds current-state inventory, repository analysis, gap analysis and baseline verification. As-is/to-be architecture, technical debt, compatibility, migration and rollback documents are included when relevant. Existing equivalents can be reused if the agreed checker and references support them. The shared project requirements, roadmap, agent instructions, engineering standards, task skill, learning record templates, ADRs and security/testing policy are merged or added as needed. See [brownfield contract](../references/brownfield-contract.md).

Existing functionality is recorded as observed, not retroactively labeled DONE. Preserve historical task records, even if their original format differs; no fabricated test records or task acceptance. New tasks start TODO. For legacy trackers, keep the original and agree a mapping or scoped backlog with explicit external prerequisites; don't force a schema conversion.

## 5. Validate a canonical brownfield plan

If the project explicitly adopts the bundled checker, copy it and its tests into its documented tooling location and use brownfield mode for **all subsequent project checks**. The canonical mode requires the usual core docs plus CURRENT_STATE, REPOSITORY_ANALYSIS, GAP_ANALYSIS and BASELINE_VERIFICATION. For the skill repository's copy of the checker:

```bash
python scripts/check_repository.py /path/to/adopted-project --brownfield
```

For a planning-only revision, save the approved pre-change TASKS.json to a safe location outside the worktree before editing (avoid secrets; do not commit the snapshot). Then compare:

```bash
python scripts/check_repository.py /path/to/adopted-project --brownfield --previous-plan /path/to/previous-TASKS.json
```

The comparison rejects removed IDs, changes to non-TODO tasks, planning-only completion, reused numeric IDs and changes to historical requirement definitions. Brownfield mode permits dependency order independent of numeric IDs, and owner-approved `SUPERSEDED` unstarted tasks with `supersededReason`. They cannot satisfy active prerequisites or cover an MVP requirement. Retired requirements retain IDs and definitions with `retiredReason`; live work cannot map to them. See [contract](../references/brownfield-contract.md) for details. The tool does not prove owner approval, Git history, source preservation or actual test/CI results; review the real diff and evidence. For a legacy tracker or custom doc layout, use an approved adapter or existing checker instead of forcing this contract. `--baseline` remains for new projects only.

## 6. Review, integrate, then execute one task

Review the actual diff, tests and baseline comparison; distinguish pre-existing failures from regressions. Authorize merge separately when the project's required CI or explicitly approved local gate passes. Open the accepted repository and use its own project-task skill, not the planning skill, for implementation. One task at a time, stable IDs, conventional commits and mandatory engineering learning records apply. Stop after each task for review; no automatic remote actions. For migration or refactoring tasks, review compatibility, backup/restore, staged rollout and rollback gates before authorizing execution.

## Updating an older generated project

Updating the installed Project Architect skill does not change a previously generated project. It remains compatible with its original checker and task workflow. If you want the new planning features inside that repo, use adoption/replanning, review the proposed changes to checker, tests, task skill copies and commands together, and preserve evidence. Do not replace an older checker or start using SUPERSEDED/retiredReason until the target explicitly opts in and its tooling supports the fields.
