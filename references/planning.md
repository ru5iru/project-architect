# Technical planning and task decomposition

## Architecture and feasibility

1. Record functional requirements with stable IDs (FR-001), measurable nonfunctional requirements (NFR-001), and non-goals. Avoid fabricated benchmarks; proposed thresholds are hypotheses until owner-approved and measured.
2. Model user flows, boundaries, components, dependencies, data model, lifecycle, failure states, interface contracts and deployment. For a CLI/library, use invocation/API examples instead of fictitious screens; for a simple script omit unnecessary databases/services. Document why each layer exists.
3. Compare realistic alternatives for significant choices, including the simplest viable approach. Use official docs for changeable facts; date source verification, distinguish tested vs documented vs inferred. No unnecessary current-version claims. Track license compatibility, package distribution and unresolved dependency risks. Use synthetic test data.
4. Identify critical risk gates: technical proof of concept, privacy/legal requirements, cost, integration compatibility, offline constraints, dependency/license feasibility, performance. Each gate has acceptance evidence, stop/go decision, alternatives and owner authority. Never make dependent tasks eligible until a gate passes.
5. Define threat model (assets, actors, trust boundaries, plausible abuse, mitigations, residual risks), security/privacy lifecycle, accessibility, error handling, testing and release/rollback approach proportional to scope.
6. Present an MVP vertical slice and later enhancements. Do not assume microservices, AI, cloud, auth or database unless needed. Document choices and consequences in ADRs.

## Granular roadmap

Use a JSON object with `project`, `taskPrefix`, `requirements` (array of `{id, description, release}`), `tasks` (array). See `assets/templates/TASKS.example.json`. The JSON is canonical for IDs, task content and state. Render a matching Markdown roadmap including ID, title, phase, release, dependencies, deliverable, acceptance, verification, requirement IDs and gate. Do not maintain conflicting status in Markdown; refer to JSON.

Task fields: `id`, `phase`, `title`, `release` (`MVP`/`LATER`), `kind` (`setup`, `spike`, `feature`, `test`, `docs`, `security`, `release`, `maintenance`), `dependsOn` (array), `requirements` (array), `deliverable`, `acceptance` (array of observable criteria), `verification` (array of concrete commands or manual evidence steps), `gate` (null or explicit owner/technical stop-go criterion), `status` (`TODO`, `IN_PROGRESS`, `BLOCKED`, `DONE`). Task IDs are stable, ordered, and never renumbered after development starts. Use a unique project prefix (uppercase 2–8 letters), three or more digits.

A task is small enough when the agent can explain a single outcome, inspect a bounded set of files, test it independently of unrelated features, and produce an atomic reviewable commit. Use contract-first splits and testable vertical slices, not tiny mechanical steps that cannot produce evidence. If an investigation is needed, make it an evidence-producing spike with explicit pass/fail/next decision, not a vague “research X”.

Example too large: “Build editor, autosave, import and export.” Better: define schema; implement create/update operations; implement validation; create editor form; add autosave debounce and error behavior; add import validation; add export; verify recovery. Adjust dependency order based on actual contracts. Test cases can accompany each change rather than being separate tickets unless they independently establish a useful test foundation.

Suggested sequence (adapt, do not blindly reproduce):
- Phase 0: reproducible bootstrap, critical feasibility and licensing gates.
- Phase 1: architecture foundation, quality tooling and contracts.
- Phase 2+: domain core, persistence, input, end-to-end feature slices, integrations, UX.
- Cross-cutting security, test, accessibility, documentation alongside affected tasks.
- Release: compatibility, performance, operational readiness, backup/rollback, distribution.
- Later: optional enhancements only when relevant; explicit release markers.

## Plan validation

For a new project all tasks initially TODO, with IDs unique and numerically/topologically ordered. For existing-project planning, preserve history and order by dependencies rather than ID; see [brownfield contract](brownfield-contract.md). New tasks remain TODO; opt-in brownfield plans may retain SUPERSEDED tasks and retired requirements with documented reasons. All prerequisites exist, no cycles, no self-dependencies, no MVP dependence on LATER. Every MVP requirement is covered by an MVP task, every mapped requirement exists, and untraced setup tasks are explicitly infrastructure. Ensure acceptance statements are observable rather than “works well”. Include tests, failure-path evidence, documentation and gates. Avoid huge artificial task counts. Phase counts in handoff come from JSON, not estimates. Material plan changes need owner approval, synchronized JSON/roadmap, and stable IDs.
