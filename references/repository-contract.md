# Required baseline repository contract

For greenfield generation, create a new project-named folder. For existing projects, follow [brownfield-contract.md](brownfield-contract.md) instead: reuse and merge approved artifacts, never scaffold over the current code. Use the chosen stack's standard layout; do not force a React/Python/Spring structure on unrelated projects. At minimum generate the following. A domain-specific doc may be merged into another if the same content is present and linked; the validator requires the core names below.

| Path | Purpose |
|---|---|
| README.md | Problem, confirmed scope, status (pre-development), architecture summary, environment prerequisites, actual setup/check commands, docs map, first task and limitations |
| AGENTS.md | Short enforceable repo policies, product constraints, sources of truth, one-task rule, Git and evidence gates |
| SKILL.md | Project-specific task execution skill with YAML name/description |
| .agents/skills/<slug>-task/SKILL.md | Identical task skill, discoverable in compatible agents. Use the skill directory of the owner's client if it differs and pass it to the checker with `--skill-dir`; record the choice in docs/DECISIONS.md |
| CONTRIBUTING.md | Contributor setup, task lifecycle, review and verification |
| CHANGELOG.md | Unreleased baseline notes; no fictitious release |
| .gitignore, .editorconfig | Stack-specific ignore rules and editing defaults; no secrets committed |
| docs/PROJECT_SPECIFICATION.md | Requirements IDs, personas, scenarios, MVP/non-goals, measurable acceptance |
| docs/DECISIONS.md | Confirmed/proposed/open/deferred decisions, assumptions, source/rationale, owner gates |
| docs/ARCHITECTURE.md | Components, data flow, boundaries, trade-offs, deployment, diagram if useful |
| docs/DATA_MODEL.md | Data schemas/lifecycle or reason no persistence/model needed |
| docs/INTERFACE_CONTRACTS.md | Public/internal interfaces, validation, errors, sample inputs/outputs |
| docs/IMPLEMENTATION_ROADMAP.md | Dependency-ordered plan and gates, matching canonical JSON |
| docs/TASKS.json | Machine-readable plan; schema in planning.md |
| docs/DEVELOPMENT_WORKFLOW.md | State transitions, eligibility, task gates, stop after each task |
| docs/GIT_WORKFLOW.md | Branching, commits, review, integration, rollback |
| docs/ENGINEERING_STANDARDS.md | Project-appropriate code, test, security, architecture, dependency standards |
| docs/TASK_DOCUMENTATION.md | Task record instructions, evidence quality, ADR policy |
| docs/SECURITY_PRIVACY.md | Threat model, mitigation, privacy, data retention, operational boundaries |
| docs/TEST_STRATEGY.md | Test levels, fixtures, failure paths, commands, CI/coverage approach |
| docs/THIRD_PARTY.md | Dependencies, licensing, sources, unverified checks and gates |
| docs/RELEASE.md | Release readiness, packaging/deployment, rollback, recovery |
| docs/AGENT_START_PROMPT.md | Short invocation for the first and later tasks |
| docs/templates/TASK_RECORD.md | Mandatory per-task learning record |
| docs/templates/ADR.md | Architecture decision record |
| docs/adr/ | Initial accepted or proposed significant decisions; link from docs |
| docs/evidence/STARTER_VERIFICATION.md | Actual baseline checks and unresolved issues, not roadmap task completion |
| docs/evidence/README.md | Where engineering learning records live |
| tools/check_repository.py or equivalent | Deterministic plan/evidence checks and tests |
| .github/pull_request_template.md | If GitHub workflow planned; otherwise equivalent review checklist |
| CI config | Stack/host-specific commands, not claims that CI ran; defer explicitly if provider undecided |
| Source/config/tests/fixtures | Minimal runnable skeleton if feasible, synthetic sample data, initial checks. Keep product tasks unimplemented. |

Use templates as starting points, not generic final docs. Replace tokens (`{{PROJECT_NAME}}`, `{{PROJECT_SLUG}}`, `{{TASK_PREFIX}}`, etc.) in live docs and adapt actual commands. Intentional placeholders in templates/examples are allowed. In final repository, every reference must point to an existing file or clearly describe a planned output. Include at least one concrete example of task-record quality, labeled illustrative and not real evidence. Add project-specific guides as needed (e.g., compiler POC, API, migrations, UI, deployment, domain constraints). Do not carry over material from any other project or example.

## Delivery and verification

Use actual stack checks if tools/dependencies available. If offline or dependency installation blocked, verify plan/docs with lightweight tools, report build NOT RUN and put install/lockfile/validation in first tasks. Avoid claiming a generated app is runnable until tested. Never fabricate CI, benchmarks, proof of concept, license approval or external publication. Inspect repo status, archive integrity and bundle clone. Preserve dotfiles in ZIP; exclude `.git`, secrets and generated artifacts. The initial commit is a baseline-only commit; all tasks remain TODO. Create an honest local identity such as `Project Architect <project-architect@example.invalid>` only in the newly generated repo if Git needs it. No remote unless explicitly requested and supported.
