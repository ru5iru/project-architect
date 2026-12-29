# Second trial: analyzer fixes, task learnings, design system and palette

## Why

The Household Budget Planner run (first run under the trial-mode skill) confirmed the lean-documentation fixes: about 4,500 design-document words against about 15,700, a decisions-only log, no absolute paths, no over-triggered optional documents, a working UX conversation and independent QA. It also showed gaps: the analyzer counted review and handoff prompts as questions, a descriptive `Verified` value was rejected, a handoff approval was copied from an earlier gate, a journal started mid-project left 11,700 words of snapshots in the trial folder, security and privacy for a multi-person financial app was only one decision row, and the plan averaged about 150 words per task. The owner also asked that the generated task skill learn during task execution and that the UX designer choose a palette and design system.

## Implementation

- **Analyzer.** `Gate:` (`handoff`, `review`, `summary`) marks a question that is not an interview question; it is reported apart and does not count against a budget. `Verified` starts with `yes`, `no`, `partial` or `unverified`, with an optional note. A handoff `Approval` that repeats an earlier one is flagged (write `not asked: <reason>` instead). Decision IDs in `Recorded` must exist in `docs/DECISIONS.md`. `Started: mid-project` plus `trial-log/legacy/` is the way to begin a journal late.
- **Security and privacy line.** The Architect writes `Security and privacy: raised (D-nnn)` or `not needed, <reason>` in the decision log status block before planning. The checker warns when it is missing; the analyzer warns when the log says raised but the journal has no DevOps/Security entry.
- **Plan size.** Advisory warning above 140 words per task in `docs/TASKS.json`.
- **Nested Git.** The Architect says so when the project folder sits inside another repository and, with approval, gives the project its own history without touching the parent.
- **`docs/LEARNINGS.md`.** Core file, at most 12 active one-line lessons and 400 words. The task skill reads the applicable lessons before a task and adds or updates one line after it; the record has a `Learnings:` line; QA checks it; the phase-end walkthrough reviews the file. Rule-worthy lessons and changes to `AGENTS.md` or the task skill are proposed to the owner with exact wording and never applied by the agent. Checker warnings: over twelve active, duplicate IDs, a done record without the line, an unknown lesson ID.
- **UX designer.** New design-foundation step (owner's system, a fitting library with checked version and license, or a small token set) and dark-mode question; palette options with concrete values per role; a `tokens` block in `docs/UX.md` whose `pair:` lines are verified by `scripts/check_contrast.py` and by the repository checker (4.5:1 text, 3:1 large text and interface parts); a named external design skill is used if available, reproduced exactly and recorded in `AGENTS.md`. UI tasks use only the tokens, and a missing token is a decision row first.
- **Evaluation.** E33 to E37, all NOT RUN.

## Alternatives rejected

- Letting the task skill rewrite itself: it would drift silently between tasks; proposals keep the owner in control.
- A learning log per task: that is what the records already are. One short shared list is read every time.
- Estimating contrast: the household run did this by hand; a script is cheap and testable.
- A fixed list of design libraries: it would go stale; the designer proposes candidates for the chosen stack and verifies them.

## Not done

Slimming the root `SKILL.md`, a real brownfield session, client adapter notes for listing installed skills, and running any evaluation case.
