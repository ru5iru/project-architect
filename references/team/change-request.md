# Change requests after the baseline

A change request is anything new or different the owner wants once the starting documents exist: a feature, a changed rule, a dropped requirement, a new constraint. It follows this flow instead of editing documents ad hoc. It works in any mode and any client.

## Flow

1. **Restate and place it.** The Business Analyst restates the change in two or three sentences and asks the owner to correct it. Then ask only what the change leaves open, one adaptive question at a time with a recommendation, as in the interview.
2. **Impact.** Read the specification, architecture, UX, plan and decision log. List, briefly: requirements added, changed or retired (by ID); architecture or data decisions affected; screens affected; tasks that are DONE and now wrong, IN_PROGRESS and affected, or TODO and affected; risks, including security and privacy; and the effect on the MVP boundary. Say what you could not check.
3. **Options.** Usually two: the smallest change that satisfies the need, and a fuller one. Each with the tasks it adds and, if the Estimator is in play, their sizes. Give a recommendation and room for the owner's own answer.
4. **Approval.** The owner approves the exact change before any document or plan changes. Nothing is edited on assumption.
5. **Delta.** Apply it as the smallest possible delta:
   - Specification: new or changed requirement rows and scenarios, never silent edits to accepted text. A retired requirement stays with its `retiredReason`.
   - Plan: new tasks are appended with new IDs; DONE tasks are never rewritten; tasks that no longer apply are `SUPERSEDED` with the reason (brownfield rules); IN_PROGRESS work is finished or paused first, with the owner's say.
   - Architecture, UX and data model only where the change reaches them.
   - Decision log: one line per decision, referencing the change as `CR-<nnn>` in the "Why" column, plus any new assumptions.
6. **Check.** Run the repository checker (it validates the plan delta and the replanning rules). QA reviews the delta independently when the change touches accepted behavior.
7. **Handoff.** Name the first eligible new task, what moved, and what was NOT RUN.

## Rules

- A change that contradicts a decision names the decision and asks whether to reverse it; it does not quietly override it.
- Keep the trial journal (if trial mode is on) entry `kind: decision` for the approval and `deviation` for anything skipped.
- Small fixes inside an existing task's acceptance are not change requests; they are part of the task.
