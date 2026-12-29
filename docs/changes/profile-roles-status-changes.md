# Profile, on-demand roles, status, change requests and document review

## Why

After two real runs the owner asked for a skill that manages any kind of project (new or existing, any stack), not fixed project types; a stack discussion after the requirements even when a stack is named; ways to resume and to change a project later; an independent review of the starting documents; and three more roles (technical writer, data engineer, cost and effort estimator). Estimates are relative sizes. The owner's end goal for now is evaluating the skill.

## Implementation

- **Profile instead of presets.** `references/team/profile.md`: a one-line `Profile:` in the decision log status block (new or existing, UI, data, users, hosting) written by the Business Analyst after the first answers, which decides which roles join. No type list.
- **Stack review.** The Architect always runs it once the requirements are final: a named stack is confirmed and challenged once (concrete reason, trade-offs, verified facts, or "nothing clearly wins"), an unnamed stack is proposed with options, an existing repository keeps its stack and modernization is a separate proposal. One decision line records it.
- **Three on-demand roles.** `pa-data-engineer` (entities, lifecycle, migrations, imports, reports), `pa-tech-writer` (guides written from the running product, planned as tasks near release, every step followed), `pa-estimator` (S, M or L with a basis, splits for L, per-phase counts, re-sizing from results). Triggers in `handoffs.md`. New `USER_GUIDE.md` optional template; optional `size` field per task, validated by the checker, with a warning for unsplit L tasks.
- **Change requests.** `references/team/change-request.md`: restate, impact on requirements, design, DONE and open tasks, two options, owner approval, smallest delta (new IDs, supersede, never rewrite DONE), check, handoff.
- **Review of starting documents.** `references/team/baseline-review.md`: an eight-point cross-document checklist QA runs as a fresh agent. The checker adds warnings for requirement and decision IDs used in documents that do not exist, and for a missing `Profile:` line.
- **Status.** `scripts/project_status.py` prints phase, counts, in-progress and blocked tasks, next eligible task, open questions, security line, latest decisions and active lessons; `--json` available. The Architect copies it to the project's `tools/`.
- **`docs/LEARNINGS.md` no longer required.** The first version of this change made it a required file, which failed projects generated before it existed; a missing file is now a warning.
- **Evaluation.** E38 to E43, all NOT RUN.

## Alternatives rejected

- A catalogue of project-type presets: it fixes the skill to what was anticipated; the profile adapts.
- Always running all ten roles: most projects need three or four of the on-demand ones never.
- Hours as the default estimate: false precision for agent work; the owner can choose a unit.
- A `STATUS.md` file: one more document to keep in sync; the script reads what already exists.

## Not done

Slimming the root `SKILL.md`, running any evaluation case on a real client, and testing the new roles in a real session.
