# Existing-project contract

This overrides greenfield-only instructions. Preserve the repository, source behavior, history, prior documentation, task IDs and acceptance evidence. Feature planning, audit, modernization and replanning default to plan/report only. Adoption is an explicitly approved docs/tooling change, not a product implementation task.

## Proposed adoption deliverables

Reuse existing equivalents and link them, reconcile conflicts with the owner, and specialize the shared [repository contract](repository-contract.md). Never blindly replace a README, AGENTS.md (including nested files), root skill, CI, tracker, changelog or project conventions. If a name is occupied, propose a namespaced alternative and update instructions/checker paths together. For a canonical adoption with the bundled checker, use the core contract plus the four required documents below; legacy projects may use equivalent paths and an adapted checker after approval.

| Artifact under docs/ | Purpose | When |
|---|---|---|
| CURRENT_STATE.md | Revision, scope, capability inventory with evidence | Canonical adoption |
| REPOSITORY_ANALYSIS.md | Inventory, boundaries, findings and limitations | Canonical adoption |
| GAP_ANALYSIS.md | Current vs desired state; finding/requirement/task traceability | Canonical adoption |
| BASELINE_VERIFICATION.md | Environment, revision, checks, exit status, existing failures and adoption comparison | Canonical adoption |
| ARCHITECTURE_AS_IS.md | Observed components, data flows, trust boundaries | When useful; may use current-state doc |
| ARCHITECTURE_TO_BE.md | Proposed changes and trade-offs | When architecture changes |
| TECHNICAL_DEBT.md | Prioritized debt with evidence | When significant |
| MIGRATION_STRATEGY.md | Stages, data changes, rehearsal and go/no-go | Migration/modernization |
| COMPATIBILITY.md | API/data/version/client invariants | Contract-affecting change |
| ROLLBACK_STRATEGY.md | Recovery triggers, steps, verification and residual risk | Risky changes |

Generate or merge the shared specification, decisions, agent/task skills and short task records only after approval, following the lean set in documentation-policy.md; reuse the project's existing documents rather than adding parallel ones, and add security, testing or Git guidance only where the project lacks it. Use templates CURRENT_STATE.md, GAP_ANALYSIS.md and BASELINE_VERIFICATION.md in assets/templates. Record adoption verification under docs/evidence/STARTER_VERIFICATION.md if using the canonical contract; link existing baseline checks and state this is adoption, not initial development. Preserve existing source, tests, build scripts and workflow behavior unless separately authorized. Never require a new scaffold or fake evidence to satisfy a validator.

## Backlog and historical state

Retain the existing canonical tracker where practical. Inventory pre-adoption features separately as observed implemented/partial/absent/unknown. Do not create fictitious DONE tasks or retrospectively fabricate task learning records. For a legacy tracker, keep its original IDs/history and propose mapping or an independent, noncolliding scoped backlog for future work with explicit external prerequisites; an adapter must document and enforce those gates. Do not silently migrate tracker schema or duplicate completed work.

For a compatible TASKS.json, preserve all existing task and requirement IDs; allocate new IDs above the maximum number. Preserve all existing statuses, dependencies and records for DONE, IN_PROGRESS, BLOCKED and SUPERSEDED tasks during a planning-only update. Approved TODO task details may change. Use dependency order, not ID order, for brownfield plans; a new high-numbered prerequisite may precede an old TODO task. No cycles or prerequisites on superseded tasks. New tasks start TODO. If an unstarted task is no longer needed, retain it with `status: SUPERSEDED` and nonempty `supersededReason`; explicitly record owner-approved rationale and replacement if applicable in the decision ledger. Do not supersede active or completed tasks. If a requirement is retired, retain its ID and original description/release, add nonempty `retiredReason`, and record approval; it no longer requires MVP coverage. Do not map new or live TODO work to retired requirements. Existing records remain intact. Do not revise accepted scope silently: use new requirement IDs for materially different requirements, superseding TODO work with traceable rationale. Do not replan around a blocker without owner approval.

## Verification and delivery

When using the canonical contract, run `python tools/check_repository.py . --brownfield` (or equivalent command); for an approved roadmap revision capture the pre-change JSON outside the working tree and add `--previous-plan /path/to/previous-TASKS.json`. This checks structural validity and selected history invariants, not Git history, file preservation, approval or actual acceptance. New projects continue using `--baseline` for initial generation. Preserve an existing project's checker if it uses different rules; document compatibility and opt-in migration. Do not run the bundled checker against an unadopted legacy project and call missing generated docs defects.

After approval, create a short-lived `docs/adopt-project-architect` or appropriate `docs/plan-<slug>` branch from the agreed accepted base. If there are unrelated dirty changes, stop before writing; do not stash/reset/clean. Review changed paths and baseline comparison; classify PASS/FAIL/NOT RUN accurately. Stage explicit paths; local Conventional Commit only if authorized; no push, merge or remote config without explicit authorization. Return the proposed/actual diff, findings, backlog counts, checks, residual risks and next eligible task conditional on acceptance. No private archive/export by default, no new Git history, no feature execution. Owner review and the project's actual CI or approved local gate precede implementation.
