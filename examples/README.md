# Example prompts and expected behavior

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
