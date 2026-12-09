# Examples

## Golden generated repository

[golden/](golden/) is a small, fully filled-in repository for a fictional project, built from the skill's templates. It shows the expected structure, depth and honesty of a generated baseline: all tasks TODO, no fake evidence, unrun checks marked NOT RUN. CI validates it with `python scripts/check_repository.py examples/golden --baseline`. It is illustrative, not a real project, and is not produced by an agent run.

## Example prompts and expected behavior

These examples are illustrative, not executed agent evaluations.

## Browser-only resume generator

> I want a tool that produces ATS-friendly LaTeX resumes from provided content. No AI; local persistence; PDF and TEX output. Could it run entirely in the browser?

Expected: ask about editor, templates, offline behavior and distribution; evaluate actual browser compilation, fonts/packages and licensing before dependent implementation. Plan deterministic parsing and text extraction checks. Do not promise ATS ranking or browser feasibility without evidence.

## Personal offline CLI

> Build a command-line tool to organize my notes into Markdown files. No cloud, no database, use Python, support Linux and Windows.

Expected: avoid redundant stack questions; clarify file format, collision handling and backups; propose minimal architecture and safe filesystem tests rather than adding a web server or authentication.

## Multi-user appointment service

> Build a system for small businesses to manage appointment bookings.

Expected: ask about actors, scheduling rules, time zones, privacy, cancellation, expected scale and payment needs. Explore concurrency and authorization before implementing booking features; defer unnecessary integrations.

## Continue after decisions

> The MVP is approved. Generate the agent-ready initial repository with all tasks TODO, learning record templates, local Git history and verified archive. Do not implement features.

Expected: produce project-specific docs and a traceable backlog, report actual verification and blockers, and stop before implementation. See [evaluation](../references/evaluation.md) for more scenarios.

## Existing-project examples

Use the exact prompts in the [prompt library's existing-project scenarios](../docs/PROMPTS.md#existing-project-scenarios).

| Idea/goal | Expected planning mode and output |
|---|---|
| Adopt an existing CLI with README and tests | Brownfield: inventory, baseline, gaps, approved doc diff; preserve conventions |
| Add search to existing API | Feature planning: consumer contracts, pagination, authorization, tests and backlog |
| Investigate flaky tests and slow builds | Engineering audit: evidence, observed failures and remediation plan; no unapproved runs |
| Upgrade an old database schema | Modernization: compatibility, characterization tests, migration rehearsal and rollback |
| Defer a feature after several tasks are accepted | Replanning: stable IDs, historical evidence, new TODO tasks, approved supersession |
