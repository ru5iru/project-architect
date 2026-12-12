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
