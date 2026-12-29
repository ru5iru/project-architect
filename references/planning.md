# Technical planning and task decomposition

## Architecture and feasibility

1. Record functional requirements with stable IDs (FR-001), measurable nonfunctional requirements (NFR-001), and non-goals. Avoid fabricated benchmarks; proposed thresholds are hypotheses until owner-approved and measured.
2. Model user flows, boundaries, components, dependencies, data model, lifecycle, failure states, interface contracts and deployment. For a CLI/library, use invocation/API examples instead of fictitious screens; for a simple script omit unnecessary databases/services. Say why each layer exists.
3. Compare realistic alternatives for significant choices, including the simplest viable approach. Use official docs for changeable facts; date source verification, distinguish tested vs documented vs inferred. No unnecessary current-version claims. Track license compatibility, package distribution and unresolved dependency risks. Use synthetic test data.
4. Identify critical risk gates: technical proof of concept, privacy/legal requirements, cost, integration compatibility, offline constraints, dependency/license feasibility, performance. Each gate has acceptance evidence, stop/go decision, alternatives and owner authority. Never make dependent tasks eligible until a gate passes.
5. Define threat model (assets, actors, trust boundaries, plausible abuse, mitigations, residual risks), security/privacy lifecycle, accessibility, error handling, testing and release/rollback approach proportional to scope.
6. Present an MVP vertical slice and later enhancements. Do not assume microservices, AI, cloud, auth or database unless needed. Record choices and consequences in the decision log, and in an ADR only when the decision is significant and hard to reverse.

## Granular plan

Use a JSON object with `project`, `taskPrefix`, `requirements` (array of `{id, description, release}`), `tasks` (array). See `assets/templates/TASKS.example.json`. The JSON is canonical for IDs, task content and state. Do not keep a second, Markdown copy of the plan: it goes stale. README.md names the phases in a few lines and links to the JSON. A rendered view is acceptable only if a script generates it. Phase counts in a handoff come from the JSON.

Task fields: `id`, `phase`, `title`, `release` (`MVP`/`LATER`), `kind` (`setup`, `spike`, `feature`, `test`, `docs`, `security`, `release`, `maintenance`), `dependsOn` (array), `requirements` (array), `deliverable`, `acceptance` (array of observable criteria), `verification` (array of concrete commands or manual evidence steps), `gate` (null or explicit owner/technical stop-go criterion), `status` (`TODO`, `IN_PROGRESS`, `BLOCKED`, `DONE`), `surface` (where a user or caller can exercise the result: a route, command or endpoint, or `internal`) and, for an `internal` feature task, `wiredBy` (the later task that makes it reachable). A new project's `feature` tasks must declare `surface`. For parallel work add optional top-level `maxActive` (1 to 8, default 1) and per-task `touches` (paths or globs the task may change); active tasks must then have non-overlapping `touches`. Task IDs are stable, ordered, and never renumbered after development starts. Use a unique project prefix (uppercase 2–8 letters), three or more digits.

A task is small enough when the agent can explain a single outcome, inspect a bounded set of files, test it independently of unrelated features, and produce an atomic reviewable commit. Use contract-first splits and testable vertical slices, not tiny mechanical steps that cannot produce evidence. If an investigation is needed, make it an evidence-producing spike with explicit pass/fail/next decision, not a vague “research X”.

Example too large: “Build editor, autosave, import and export.” Better: define schema; implement create/update operations; implement validation; create editor form; add autosave debounce and error behavior; add import validation; add export; verify recovery. Adjust dependency order based on actual contracts. Test cases can accompany each change rather than being separate tickets unless they independently establish a useful test foundation.

## Vertical slices, not only modules

A module with passing unit tests is not a working feature. In a real build of this kind, 159 planned tasks were marked done with every check green, and an audit then found the compiler not wired in, autosave not connected to the forms and an offline status hard-coded to `true`. Plan so that cannot happen:

- **Walking skeleton first.** By the end of phase 1, one thin path runs through every layer a user touches (input to storage to output), even if rough. Later tasks widen it.
- **Every MVP requirement has a task whose acceptance is observable at a real entry point** (a route, command or endpoint). Give that task a user-facing `surface`. The checker rejects an MVP requirement covered only by `internal` tasks.
- **A task that adds a module names its caller.** Mark it `internal` and set `wiredBy` to the task that connects it, or fold the wiring into the same task. Do not leave an "app layer" that no task owns.
- **Stand-ins stay honest.** A stub, fixture or constant that replaces real behavior must be labeled, must never be shown to a user as the real thing (a status, an export, a button), and must name the task that removes it.
- **Reserve `feature` for behavior.** Foundations that deliver no behavior alone (design tokens, schemas, routing, tooling) are `setup` tasks, so `wiredBy` stays meaningful.
- **End each phase by using the product.** Add a task per phase that walks the specification's scenarios on the built application through its real entry point (browser, command or API) and records what was observed. The same task reviews docs/LEARNINGS.md with the owner: promote recurring lessons to AGENTS.md or the design documents, retire stale ones. Calling modules from a test, however many modules it chains, is an integration test, not a walk-through. In the real build above, tasks named "end-to-end" passed on module-level tests while 13 user-facing components from phases 6 to 8 were never mounted in the app.

Suggested sequence (adapt, do not blindly reproduce):
- Phase 0: reproducible bootstrap, critical feasibility and licensing gates.
- Phase 1: architecture foundation, quality tooling and contracts.
- Phase 2+: widen the first slice: domain core, persistence, input, integrations, UX. Each phase ends with a user-level walk-through.
- Cross-cutting security, test, accessibility and documentation work happens inside the tasks it affects, not in separate tasks. Plan a `docs` task only for a deliverable a user reads (a manual, a migration guide), and give it a surface.
- Release: compatibility, performance, operational readiness, backup/rollback, distribution.
- Later: optional enhancements only when relevant; explicit release markers.

## Plan validation

For a new project all tasks initially TODO, with IDs unique and numerically/topologically ordered. For existing-project planning, preserve history and order by dependencies rather than ID; see [brownfield contract](brownfield-contract.md). New tasks remain TODO; opt-in brownfield plans may retain SUPERSEDED tasks and retired requirements with documented reasons. All prerequisites exist, no cycles, no self-dependencies, no MVP dependence on LATER. Every MVP requirement is covered by an MVP task, every mapped requirement exists, and untraced setup tasks are explicitly infrastructure. Ensure acceptance statements are observable rather than “works well”. Include tests, failure-path evidence and gates; documentation changes are part of the task that causes them. Avoid huge artificial task counts. Phase counts in handoff come from JSON, not estimates. Material plan changes need owner approval and stable IDs.
