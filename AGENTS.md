# Agent instructions for maintaining Project Architect

This repository contains the reusable planning skill. Root `SKILL.md` is the skill users invoke to plan new or existing projects, not a task backlog for maintaining this repository. Do not generate an application inside this repository unless explicitly asked and use a separate directory.

- Read README, CONTRIBUTING, relevant references, and the maintenance guide before editing.
- Work on one requested change at a time. Preserve existing user changes; check Git status and use a short-lived branch. Do not modify global configuration or push/merge/release without authorization.
- Keep skill YAML, paths, templates, docs, checker contracts and tests consistent. A new required generated file needs a template, a golden example entry and a checker update together.
- Keep agent client names out of `SKILL.md`, `references/` and `assets/`; client-specific notes belong in `adapters/`. Record a client as tested only from a real run, in `docs/COMPATIBILITY.md`; never edit an old result. Keep instructions project-agnostic. Use focused, readable, standard-library tools. Do not add dependencies unnecessarily.
- Preserve the discovery and feasibility gates, granular task planning, all-TODO greenfield baseline and history-preserving, explicitly approved brownfield adoption, one-task execution, short task records, lean purposeful documentation, and honest verification policies.
- Test happy paths, invalid inputs and regressions. Run `python scripts/test_checker.py`, `python scripts/test_check_skill.py`, `python scripts/test_check_doc_freshness.py`, `python scripts/test_analyze_trial.py`, `python scripts/check_skill.py`, `python scripts/check_repository.py examples/golden --baseline`, and `git diff --check`. Record actual outputs; mark unavailable checks NOT RUN. Native agent execution requires separate evaluation. Maintain backward compatibility of the default checker; test brownfield opt-in, history preservation and read-only planning boundaries.
- For substantive changes create `docs/changes/<descriptive-slug>.md` with implementation, rationale/alternatives, practices and patterns, failure/security considerations, tests, learning and limitations. Update CHANGELOG.
- Use Conventional Commits, stage only intended files, and stop after the requested change for review. No invented CI, acceptance, license approval or compatibility claims.

Generated-project agents instead follow the project-specific instructions created from `assets/templates/AGENTS.md` and `assets/templates/TASK_SKILL.md`.
