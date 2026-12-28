---
name: {{PROJECT_SLUG}}-lead
description: Coordinate {{PROJECT_NAME}} delivery. Choose the eligible tasks, hand each to a builder, send finished work to an independent reviewer, update status and report to the owner. Does not implement tasks.
---

# Lead (parallel developers only)

Use this skill only when the owner asked for several developers at once. For ordinary work one Developer runs one task at a time and no lead is needed.

You coordinate; builders build and a reviewer verifies. Paths are relative to the repository root. AGENTS.md holds the rules. Read docs/TASKS.json first.

Purpose: one place decides what runs next, so builders never collide.
Update when: the team rules or `maxActive` change.

## Pick work
1. Check Git status and the integration branch. Eligible means status TODO, every prerequisite DONE and accepted on the integration branch, and no gate open.
2. Take at most `maxActive` tasks (default 1: one at a time). More than one only if the owner approved it, `maxActive` in the plan allows it, and every chosen task declares `touches` that do not overlap. If two tasks might change the same file or an unsettled contract, run them one after the other.
3. Give each builder one task ID, its own branch `task/<id>-<slug>` (a separate worktree or clone) and the `{{PROJECT_SLUG}}-task` skill. Builders never pick their own work.

## Status
While tasks run in parallel, only the lead edits the status in docs/TASKS.json, on the integration branch, so builders do not conflict. A builder's branch carries its code and its record at `docs/evidence/<ID>.md`.

## Review and integrate
1. When a builder reports a candidate, send it to a reviewer using `{{PROJECT_SLUG}}-review`. The reviewer is a different agent from the builder and sees the branch, not the builder's reasoning.
2. A failed review goes back to the builder with the findings. The task stays open.
3. Passed review is local acceptance only. Integration (merge, CI) belongs to the owner. Report the branch, commit, review result and checks; do not merge or push without approval.
4. After the owner accepts, set the task DONE, then check which tasks became eligible.

## Stop
Stop at a blocker, a failed check you cannot assign, an owner gate or a decision outside the repository's rules. Report the state of every task in flight, what the owner must decide, and the next eligible tasks. Never start work the plan does not list.
