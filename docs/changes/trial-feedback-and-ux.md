# Trial feedback, trial journal and UX designer

## Why

The first real run (Codex on Windows, a personal reading tracker) produced a sound plan and a working team flow, but the documents were not lean. `DECISIONS.md` was 4,300 words, 27% of all documentation: 54 rows, 41 interview answers repeated again, and a third copy in the specification's "Interview state". About 18 rows were handoffs or process steps. Optional documents were over-triggered (`THIRD_PARTY.md`, eleven copied license files and an advisory audit for a personal app). Total core documents were about 10,600 words before any product code. Every one of 41 answers took the recommendation, so adaptive branching was never exercised, and 10 of the 41 interactions were handoff approvals. Security review fired for the owner's own notes on their own machine. The owner's absolute local path was committed. A Windows bug in `--skill-dir` validation was fixed in the project's copy, and the checker's messages pointed at skill files that a generated project does not have.

The owner then asked for three things: fix these, make the skill record everything in the testing phase so it can be verified, and give the UX designer the ability to discuss with the owner and design UIs and wireframes.

## Implementation

- **Decision log, not transcript.** New `DECISIONS.md` template: status block for resuming, one-line decisions with the rejected option, open questions, assumptions, sources. The protocol and documentation policy say to record decisions, never the conversation, handoffs, approvals or local paths.
- **Word budgets.** Advisory warnings: README 600, AGENTS 700, specification 1000, architecture 1200, decisions 1200, UX 800 and 7,000 for all core documents; fenced diagrams and wireframes do not count. Warnings also flag absolute local paths and interview or session log sections. Run on the trial project they flag all of the above. Budgets are not applied with `--brownfield`.
- **Triggers.** `THIRD_PARTY.md` only for redistribution or a compliance need (a lockfile is the provenance; do not copy dependency licenses). Security review for other people's data, credentials, payments or untrusted input beyond localhost; for the owner's own non-sensitive local data the Architect asks once.
- **Interview cost.** Roles state a question budget first and keep to it, offer a fast path (all recommendations in one summary) when the owner keeps accepting them, and put the handoff approval in the next role's first question.
- **Generated AGENTS.md** carries the documentation rules (self-contained, so the budgets and triggers survive without the skill).
- **Checker.** Windows drive and rooted paths are rejected for `--skill-dir` (taken from the trial project's fix, with its tests); messages no longer reference skill-internal files.
- **Trial mode (on by default in this testing phase).** `trial-log/` in the project holds a format spec and `session.md`, an append-only journal: each question as shown, answers verbatim, decisions, handoffs with approvals, commands and results, deviations from the skill's rules and observations about it. `scripts/analyze_trial.py` reads the journal and documents and reports protocol findings (questions without a reason, recommendation or alternatives; two questions without an answer between; answers not recorded; budget overruns; handoffs without approval; a long run of accepted recommendations), every deviation and observation, document sizes and checker warnings. It is read-only and exits 1 on findings.
- **UX designer.** `references/team/ux-design.md` and a rewritten role: a design conversation (context, flows, structure, layouts with two options, visual direction with concrete tokens, components and states, responsive, accessibility), a fidelity ladder for wireframes (outline, ASCII, Mermaid, SVG, static HTML prototype, image) offered only where words are not enough with the format asked once, a one-screen-at-a-time review loop, exact reproduction of owner designs, read-only inspection of an existing UI, honest rendering checks, and placement rules. The `UX.md` template gains visual direction, responsive and wireframe sections.
- **Evaluation.** E30 (trial journal), E31 (UX conversation and wireframes), E32 (decision log). All NOT RUN.

## Alternatives rejected

- Budgets as errors: they would block honest long projects; warnings surface them for review.
- A project-wide "lite profile": the default, not the profile, was the problem.
- Logging only a summary in trial mode: the point is to verify behavior against what was actually said.
- A separate UX tool or generated design files by default: wireframes are an offer, and a prototype folder exists only on the owner's request.

## Failure and security considerations

- The journal holds the conversation verbatim and sits in the project folder; the intake tells the owner, the rules forbid secrets and absolute paths, and the folder is deleted when the trial ends.
- The journal is written by the same agent it audits. It can omit things. The analyzer checks structure and consistency, not honesty; compare it with the client's own transcript for the first runs.
- Word budgets are judgment calls and can be gamed by splitting files; the policy tells roles to cut repeated facts, not to move them.

## Tests

`test_checker.py` 49 (Windows paths, budgets, paths, log headings, fenced blocks, total budget), `test_analyze_trial.py` 6, `test_check_skill.py` 24, `test_check_doc_freshness.py` 6. Golden example clean.

## Limitations

None of this has run on a client. The recommended-share and fast-path findings are heuristics. Rendering checks for wireframes depend on the client having a browser or renderer.
