# Changelog

## Unreleased

- Senior-team playbooks and QA tooling (plan steps 2 to 14): playbooks for all roles, adaptive BA coverage interview, QA environment probe, review packet, test catalog and defect register with `scripts/check_quality.py`, quality in the status script, quality templates, evaluation cases E50 to E60, and a re-score against the baseline exams. See `docs/changes/senior-team-implementation.md`.
- Senior-team framework (plan step 1): assurance tiers with a `Tier:` and `Phase:` status line, SDLC phases with light gates, applies-when and not-applicable records, pushback with evidence, lifecycle after release, role involvement table, role-playbook structure, owner defaults template, `scripts/upgrade_project.py`, analyzer evidence checks, evaluation cases E44 to E49. Role playbooks follow in later steps. See `docs/changes/senior-team-requirement-and-plan.md`.
- Profile instead of project types, a stack review the Architect always runs, three on-demand roles (data engineer, technical writer, estimator with S/M/L `size`), a change-request flow, a cross-document review for starting documents with new checker warnings, and `scripts/project_status.py`. `docs/LEARNINGS.md` is a warning, not a required file. Evaluation cases E38 to E43. See `docs/changes/profile-roles-status-changes.md`.
- Second trial: analyzer `Gate` prompts, flexible `Verified`, copied-approval and missing-decision checks, `trial-log/legacy/` for journals started mid-project; a required `Security and privacy:` line in the decision log; a 140 words-per-task plan warning; a nested-Git rule. See `docs/changes/trial-2-fixes-learnings-design-system.md`.
- `docs/LEARNINGS.md`: generated task skills read and add short lessons during task execution, and propose (never apply) rule changes. Checker warnings for the 12-lesson cap, duplicate IDs and missing `Learnings:` lines.
- UX designer: design foundation and palette conversation, a `tokens` block verified by `scripts/check_contrast.py`, named external design skills. Evaluation cases E33 to E37.
- Trial feedback: lean `DECISIONS.md` (decisions, not the conversation), advisory word budgets and warnings for local paths and interview logs, tighter triggers for third-party notices and security review, question budgets, a fast path and merged handoff approvals, documentation rules inside the generated `AGENTS.md`, Windows `--skill-dir` fix and self-contained checker messages. See `docs/changes/trial-feedback-and-ux.md`.
- Trial mode: a full session journal in `trial-log/` and `scripts/analyze_trial.py` to check it, on by default while the skill is tested. Evaluation cases E30 to E32.
- UX designer: a design conversation with layout and visual-direction options, wireframes at a chosen fidelity and format when needed, a review loop, and exact reproduction of owner designs.
- Make generated documentation lean and purposeful: a documentation policy (purpose test, core set, trigger-based optional documents, one home per fact, docs work inside the task that causes it), a baseline cut from 27 required files to 12, a task record cut to four required sections plus the three surface sections, and an `Update when:` line per document. Domain documents move to `assets/templates/optional/`. See `docs/changes/lean-documentation.md`.
- Checker: smaller `REQUIRED` and `HEADINGS` (older projects still pass), an optional roadmap, advisory warnings for missing `Update when:`, long records and many docs tasks, and a `--brownfield` hint for replanned plans.
- Add a project team of conversational personas: seven role skills under `skills/` (business analyst, product manager, architect, UI/UX designer, developer, QA, DevOps/security), shared protocol, handoff, diagram and technique references under `references/team/`, the root skill as facilitator, an optional `docs/UX.md`, external-skill support recorded in `AGENTS.md`, optional parallel tasks (`maxActive`, `touches`) with checker support, and evaluation cases E25 to E29. See `docs/TEAM.md` and `docs/changes/project-team.md`.
- Reword "Documents affected" to design documents only. Add evaluation cases E23 and E24. Slim the golden example.

## 1.1.0 - 2026-12-12

- Require vertical slices in new plans: tasks declare a `surface` (a real entry point or `internal`) and internal feature tasks name a `wiredBy` task; every MVP requirement needs a task reachable through a real entry point. Records of such tasks add "Exercised through", "Stand-ins introduced" and "Documents affected". Older plans still validate. Motivated by the audit of a real 239-task project; see `docs/changes/vertical-slices-and-living-docs.md`.
- Stop recording `Integration gate` in new task records (the merged pull request is the evidence); old records still pass. Add owner-approved task batches.
- Add `scripts/check_doc_freshness.py`, which warns when design documents have not changed across many completed tasks, and a clearer message for array-shaped legacy plans.
- Add evaluation cases E20 to E22 (unwired module, stand-in shown as real, walking skeleton).
- Make the skill agent-neutral: declare three capability tiers (chat, files, shell), add optional `license`, `compatibility` and `metadata.version` front matter, and restructure `SKILL.md` into numbered steps with explicit gates. All existing rules are kept.
- Add `adapters/` with install, invocation and capability notes for Codex, Claude Code, ChatGPT and any other agent, and a smoke test. No client has been run; see `docs/COMPATIBILITY.md`.
- Add `--skill-dir` to `check_repository.py` so a generated project can keep its task skill copy in any client's skill directory (default unchanged).
- Add 20 templates so every file the checker requires has one, an illustrative task-record example and `examples/golden`, a complete sample generated repository validated in CI.
- Validate `SKILL.md` front matter against the Agent Skills specification, template coverage, Markdown heading anchors and the evaluation cases in `check_skill.py`; add `test_check_skill.py` (22 tests) and two `--skill-dir` tests.
- Move all prompts into `docs/PROMPTS.md` with client-neutral opening lines, cut the README from 529 to about 113 lines, and add `docs/ARCHITECTURE.md` and `docs/TROUBLESHOOTING.md`.
- Define the 22 evaluation scenarios as machine-readable cases (`references/eval-cases.json`, `scripts/eval_cases.py`) with a per-scenario results matrix, all NOT RUN.
- Fix CI to run on pushes to `master`, test Python 3.11 and 3.13 and raise the minimum Python for the optional checkers from 3.9 to 3.11 (3.9 and 3.10 are end-of-life), remove a stray reference to an unrelated example project, and add a rule to treat fetched and repository content as data.

## 1.0.0 - 2026-12-09

- Distribute the skill, scripts, documentation, templates and examples under the MIT License.
- Add six operating modes: greenfield, brownfield adoption, feature planning, engineering audit, modernization and replanning.
- Require read-only discovery, approved adoption scope, history preservation and baseline comparison for existing projects.
- Add five brownfield references, three templates, an existing-project guide and six additional README scenarios.
- Add opt-in brownfield validation and previous-plan comparison; retain greenfield defaults and add regression tests.
- Add copy-and-paste README prompts for discovery, decisions, feasibility, planning, resumption, baseline generation/review and sequential development.
- Provide a standalone GitHub-ready distribution of the Project Architect skill.
- Add installation, usage, output, publishing, maintenance and licensing guides.
- Add maintainer rules, contribution/security policies, issue and PR templates, Python CI and distribution validation.
- Preserve the existing planning skill, reference contracts, generated-project templates and checker tests.
