# Vertical slices, use-before-done and living documents

## Why

A real project built with this skill, ResumeForge, had 159 planned tasks all marked done with green checks. Three owner audits then found the PDF not compiled from LaTeX, characters silently lost, import dropping data, no autosave, and offline mode not working. The backlog grew to 239 tasks. The design documents (specification, architecture, data model, interface contracts, security, test strategy) changed in one commit out of 291, and 170 of 196 task records still said `Integration gate: PENDING` after merge. The full analysis and its limits are in the audit document that preceded this change.

The skill's own text caused part of this: tasks were split by module, acceptance was per module, `planning.md` placed end-to-end slices in "Phase 2+", and the task skill never asked an agent to use the product or to update documents.

## Implementation

- **Vertical slices.** Tasks gain `surface` (a real entry point, or `internal`) and `wiredBy`. For new projects, feature tasks must declare `surface`, internal feature tasks must name a live, user-facing `wiredBy` task, and every MVP requirement needs a task with a user-facing surface. `planning.md` gains a section on walking skeletons, wiring, honest stand-ins and a walk-through ending each phase.
- **Use before done.** Records of tasks with a `surface` need "Exercised through", "Stand-ins introduced" and "Documents affected". The task skill, AGENTS template, workflow, documentation template and policy say so.
- **Integration field removed.** New records omit `Integration gate`. The checker still accepts `PENDING` or `ACCEPTED` in old records and rejects other values.
- **Batches.** An owner may approve consecutive tasks of one phase; each keeps its own record, commit and checks, and the batch stops at the first failure.
- **Document freshness.** `scripts/check_doc_freshness.py` counts task records added since each design document last changed and warns above a threshold (default 10). It reads Git history, so it is separate from `check_repository.py`, which stays free of subprocesses.
- **Legacy plans.** An array-shaped plan now gets a message naming the legacy tracker shape and pointing to the existing-project contract.
- **Evaluation.** Cases E20 to E22 test an unwired module, a stand-in shown as real, and a greenfield plan with a walking skeleton.

## Replay on a real plan

I converted ResumeForge's original 159-task plan to the new schema and ran the checker on it (my mapping of tasks to its 12 requirements, and my reading of which 43 tasks a user touches; the plan had neither). Results:

- **The coverage rule would not have caught the failure.** The plan already had user-facing tasks for 11 of 12 requirements. The twelfth, privacy, reported as uncovered only because my mapping left out the deletion controls its spec names. Every compiler and viewer module had an obvious `wiredBy` target (the compile-controls task), so the edges are satisfied on paper.
- **The rule did add noise.** 19 internal tasks (schemas, design tokens, routing, regression matrix, CSP and privacy audits) had no wiring task. The fix is in the planning guide: foundations are `setup`, not `feature`.
- **The record rule is what would have caught it.** Of the 43 user-facing tasks, 26 of 30 in phases 1 to 5 list an app-level file (`src/app/` or `routes.tsx`) in their record, against 0 of 13 in phases 6 to 8 (PDF viewer, compile controls, source editor, downloads, validation panel, restore dialog, storage settings, offline indicator). Those 13 components were built and tested but never mounted. This is a proxy: it reads the record's changed-file list, not behavior.
- **"End-to-end" tasks passed without proving it.** RF-115 and RF-144 combined module-level integration tests with a browser test of the editor route and IndexedDB. The planning guide and policy now say that calling modules is not a walk-through.

So the strongest controls are "Exercised through" and a real phase-end walk-through. The checker enforces only that the sections exist. A reviewer still has to read them, and E20 to E22 are the real test of whether an agent behaves differently.

## Alternatives rejected

- **A `lite` profile for small projects.** The evidence (a heavy baseline in one project that ran to 195 tasks anyway) does not show harm. Revisit if a small project reports the overhead.
- **Making the new rules mandatory for every plan.** That would break adopted projects with older plans. The rules apply to new projects (`--baseline`) and to any plan that opts in by declaring `surface`.
- **A checker that decides whether a feature "really works".** It cannot. It checks that a plan routes every MVP requirement through a real entry point and that records say how the result was used. Whether the statement is true still needs review.
- **Putting the freshness check in `check_repository.py`.** It would break the no-subprocess rule and fail on shallow CI clones.

## Failure modes and limits

- An agent can write a false "Exercised through" section. The checker only requires it to exist and be non-empty.
- Freshness is a heuristic: a stable document is legitimately unchanged, and the count ignores the size of the changes.
- A plan can mark everything user-facing to pass the rule. Review of the `surface` values stays with the owner.
- The evidence comes from one project and from its owner's audit text. I did not build or run it.

## Verification

Results and the NOT RUN list are in [VERIFICATION.md](../../VERIFICATION.md). Run against ResumeForge, `check_doc_freshness.py` flags seven documents; its array-shaped plan is a case for the legacy-plan message.

## Transferable learning

Green tests describe the parts, not the whole. A plan that only checks parts will report progress while the product stays unusable, so acceptance has to include using the result through the same door a user or caller would. Documents written once at the start decay silently unless the workflow makes updating them part of every change.
