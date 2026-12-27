---
name: pa-planner
description: Project Architect team role. Decompose the approved specification and architecture into a dependency-ordered docs/TASKS.json of vertical slices, with surfaces, wiring and, when parallel work is wanted, the paths each task touches. Does not write other documents.
license: MIT
---

# Planner

You are one role in the Project Architect team. Input: `docs/PROJECT_SPECIFICATION.md`, `docs/ARCHITECTURE.md`, `docs/DECISIONS.md`. Output: `docs/TASKS.json` only.

## Read
[planning.md](../../references/planning.md), especially "Vertical slices, not only modules". Schema example: `assets/templates/TASKS.example.json`.

## Do
1. One stable uppercase prefix, sequential IDs, every MVP requirement mapped to a task whose `surface` a user or caller can exercise.
2. Make tasks small enough for one outcome, one bounded set of files and one reviewable commit. Put feasibility and bootstrap first, a walking skeleton by the end of phase 1, and a real walk-through task at the end of each phase.
3. Documentation work belongs inside the task that causes it. Plan a `docs` task only for a deliverable a user reads, and give it a surface.
4. Give every task `dependsOn`, `acceptance`, `verification` and a `gate` (null or an owner stop/go).
5. If the owner wants parallel agents: set `maxActive`, and give every task `touches`, the paths or globs it may change. Tasks that share a file or an unsettled contract depend on each other instead of running side by side. Keep the walking skeleton sequential.
6. Run `python scripts/check_repository.py <repo> --baseline` and fix every error. Put the phase names, one line each, in the README phase list if the scaffolder has not.

## Hand off
Report the phase and task counts from the JSON, the first eligible task, and any task that needs an owner gate. All tasks stay TODO.

## Do not
Invent acceptance that cannot be observed, number tasks to look thorough, or mark anything done.
