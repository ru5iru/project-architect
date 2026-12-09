# Brownfield planning expansion

Historical implementation record. See [VERIFICATION.md](../../VERIFICATION.md) for current checks and [licensing](../LICENSING.md) for the distribution terms.

## Objective and implementation

Extend the existing greenfield planner without rewriting the original workflow or requiring existing generated projects to migrate. The feature commit `05cf7ef` is based on `4169005`, which includes the README usage-scenarios update. `SKILL.md` now selects six modes from intent and routes existing repositories through explicit discovery and approval gates. Five reference documents cover evidence, adoption, features, replanning and modernization; three reusable templates capture current state, gaps and verification. README scenarios 11–16, the existing-project guide and related maintenance/usage docs explain exact prompts, authorization and handoff. The generated task templates remain one-task-at-a-time and accommodate an agreed integration branch.

`scripts/check_repository.py` adds opt-in `--brownfield` and `--previous-plan` (planning-only). `check_plan` retains greenfield numeric order and all-TODO behavior when requested. Brownfield mode permits a higher numbered prerequisite to precede a lower numbered TODO task while still requiring topological order. `check_revision` compares snapshots and rejects removal of IDs, changes to non-TODO records, premature completion, numeric ID reuse and historical requirement redefinition. `SUPERSEDED` retains obsolete TODO tasks without counting them as completed or providing coverage; `retiredReason` preserves retired requirements. `check_skill.py` checks the new distribution files. The existing CI invokes the expanded suite without new dependencies.

## Best practices, decisions and alternatives

- Backward-compatible opt-in rather than replacing the existing tracker schema or globally relaxing the validator. Existing generated projects remain unchanged unless owners adopt the new contract. A legacy tracker can keep its own schema and use an adapter.
- Read-only analysis followed by explicit approval of a bounded diff is safer than automatically generating starter files over live repositories. Preserve Git history, dirty worktrees, nested instructions and pre-existing failures. Treat observed functionality as inventory rather than fictitious DONE tasks.
- Stable identity and execution order are separate concepts. Topological order preserves the dependency invariant without renumbering older tasks. Supersession rather than deletion preserves history without making obsolete work eligible. Retire requirements explicitly instead of silently changing past definitions.
- Separate planning from task execution; keep reference details outside the main skill. The validator uses small pure functions and standard-library I/O; no new design pattern or package is justified. Structural checks are deterministic, not a substitute for human review.
- Keep exact examples in README and use a dedicated guide for operational details. Retain the original prompts for greenfield and sequential development.

## Failure modes, security and limitations

Safeguards address destructive Git changes, blind overwrites, executing untrusted scripts, leaking sensitive files, unsafe migrations, regressions, ID reuse and misleading acceptance. Instructions are not a sandbox or a guarantee of agent behavior. The validator cannot verify actual owner approval, Git history, source preservation, baseline accuracy, correctness of findings or real CI. The comparison needs an authentic pre-change snapshot and is not suitable for ordinary task execution status transitions. Existing custom trackers and file layouts need an agreed mapping or adapted checker. No production operations, network actions or remote publishing occurred.

## Verification and transferable learning

- Python 3.13.5: `python scripts/test_checker.py` — 20 tests passed (8 existing, 12 brownfield). Cases cover high-ID prerequisite, cycles, numeric duplicates, preserved completed/active state, removed/reused IDs, premature completion, supersession, retirement, requirement history and adoption documents.
- `python scripts/check_skill.py` — PASS: distribution, manifest, sample greenfield plan and relative links.
- `git diff --check` — PASS. Local package checks are recorded in VERIFICATION.md.

For incremental planning, requirements and task history must be immutable where accepted; new work can have a new identifier without losing dependency correctness. Comparing before/after plans adds useful guardrails beyond validating a single snapshot. An agent workflow needs explicit scope and authority checks even when a validator exists.

Native installation, full agent evaluation and hosted CI were NOT RUN for this implementation record. Those limitations do not establish current CI or release status; consult the current verification report and actual GitHub results.
