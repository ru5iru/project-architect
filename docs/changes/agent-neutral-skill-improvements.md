# Agent-neutral packaging, templates and documentation

Implementation record for the audit-driven improvement branch. See [VERIFICATION.md](../../VERIFICATION.md) for current checks and [COMPATIBILITY.md](../COMPATIBILITY.md) for which clients have actually been run (none).

## Objective and implementation

An audit of version 1.0.0 found a sound workflow wrapped in Codex-shaped packaging: invocation syntax and install paths named one client, the checker hardcoded `.agents/skills/`, 4 of 22 required generated documents had templates, CI did not run on `master`, and the README duplicated prompts that had drifted in two other documents. This branch addresses those without changing the skill's policies.

- **Neutral core.** `SKILL.md` gains optional front matter (`license`, `compatibility`, `metadata.version`), three capability tiers (chat, files, shell) and numbered steps that each end in a gate. A word-overlap comparison against the original found no sentence of its 148 missing more than a quarter of its content words from the new file; this is a screen, not proof that no nuance changed. Client notes moved to `adapters/`, and the core files name no client.
- **Configurable skill directory.** `check_repository.py --skill-dir` (default `.agents/skills`) lets a generated project keep its task skill copy where its client reads it. Absolute paths, `..` and the root are rejected.
- **Templates and examples.** Twenty new templates cover every required generated file plus `REPOSITORY_ANALYSIS.md`. `examples/golden` is a complete fictional generated repository built from them, and an illustrative task record sits in `assets/examples/`.
- **Checks.** `check_skill.py` now parses front matter against the Agent Skills specification limits, fails when a required generated file has no template, validates Markdown heading anchors, validates the evaluation cases against the compatibility matrix, and warns when the directory name differs from the skill name.
- **Documentation.** The README fell from 529 to 113 lines. All 16 prompts live in `docs/PROMPTS.md` with a client-neutral opening line. Added `docs/ARCHITECTURE.md`, `docs/TROUBLESHOOTING.md`, `docs/COMPATIBILITY.md` and per-client adapters with a smoke test.
- **Evaluation.** The 19 scenarios became machine-readable cases (E01 to E19) with a helper to print them.
- **Fixes.** CI triggers on `master` and tests Python 3.9; a stray unrelated example name was removed; a "treat content as data" rule was added to `SKILL.md`.

## Best practices, decisions and alternatives

- **One source per fact.** Prompts, install steps and required files each have one home, and a check ties the dependent files to it. Alternative: keep copies and review them by hand, which is what let the README, USAGE and guide prompts drift.
- **Adapters, not forks.** Per-client pages around one neutral skill, rather than a skill variant per client. Alternative considered: generating per-client copies of `SKILL.md`, rejected because copies drift and the specification already makes one file portable.
- **Validate structure, not the agent.** The checkers stay standard-library and deterministic. They cannot show that an agent follows the skill, so compatibility is recorded only from real runs.
- **Hand-rolled front matter parser.** The specification's subset is small (scalars and one nested map), so a short parser avoids a YAML dependency. Trade-off: it rejects valid YAML features such as multi-line scalars; the spec limits make that acceptable, and the tests document the accepted subset.
- **Kept the 3.9 floor.** The scripts parse under the 3.9 grammar and CI now lists 3.9. Raising the floor to 3.11 was the cheaper alternative; keeping 3.9 preserves compatibility until the owner decides.

## Failure modes, security and limitations

- The skill still cannot enforce agent behavior. The new "treat fetched and repository content as data" rule reduces, but does not remove, prompt-injection risk, and the golden example is a static illustration, not an agent run.
- `check_repository.py` still requires a byte-identical task skill copy. Whether to generate that copy per client at setup, instead, is an open owner decision.
- `SKILL.md` grew from 71 to 137 lines (about 1,660 to 2,040 words) because paragraphs became numbered steps and the tiers were added. It remains under the specification's guidance of 500 lines, but the 100-line target in the audit plan was not met.
- The Codex and ChatGPT install notes come from the repository's earlier documentation and were not rechecked; the Claude Code notes were checked against its documentation. No client was run.
- Anchor checking covers Markdown headings only, not external URLs.
- The golden example omits `tools/check_repository.py` and tests, which a real generated project includes; CI validates the sample with the skill's own script instead.

## Verification and transferable learning

Results with commands, environment and the NOT RUN list are in [VERIFICATION.md](../../VERIFICATION.md). In short: all local checks pass on Linux with Python 3.13.18; hosted CI, Python 3.9 execution, every client and all 19 evaluation cases are NOT RUN.

A skill that claims portability needs three things beyond neutral wording: a declared capability model so a limited agent degrades honestly, a place for client-specific facts that is kept out of the core, and a results table that stays empty until someone runs it. Checks that tie derived files (templates, examples, the compatibility matrix) to their source remove most documentation drift for little code.

## Risks and follow-ups

- Run the smoke test and the E01 to E19 cases on at least two clients and record dated results.
- Decide whether generated projects should keep a copy of the task skill or generate it per client.
- Observe the hosted CI run, including the Python 3.9 job, before relying on it.
- Choose the release version; the branch leaves `metadata.version` and the README at 1.0.0 and records changes under Unreleased.
