# Required baseline repository contract

For greenfield generation, create a new project-named folder. For existing projects, follow [brownfield-contract.md](brownfield-contract.md) instead: reuse and merge approved artifacts, never scaffold over the current code. Use the chosen stack's standard layout; do not force a React/Python/Spring structure on unrelated projects.

The baseline is deliberately small. Follow [documentation-policy.md](documentation-policy.md): a document exists because a reader will look for it, each fact lives in one place, and optional documents are added only when their trigger is true. The validator requires exactly the files below.

| Path | Purpose |
|---|---|
| README.md | Problem, scope, status, prerequisites, real commands, documentation map, phases and first task |
| AGENTS.md | Short enforceable rules, constraints, commands, Git and evidence gates |
| SKILL.md | Project-specific task execution skill with YAML name and description |
| .agents/skills/<slug>-task/SKILL.md | Identical task skill, discoverable in compatible agents. Use the owner's client directory if it differs, pass it to the checker with `--skill-dir`, and record the choice in docs/DECISIONS.md |
| .gitignore, .editorconfig | Stack-specific ignore rules and editing defaults; no secrets committed |
| docs/PROJECT_SPECIFICATION.md | Requirement IDs, scenarios, MVP and non-goals, measurable acceptance |
| docs/ARCHITECTURE.md | Components, data and interfaces, trade-offs, risks; security, deployment and testing sections only when they carry weight |
| docs/LEARNINGS.md | Active one-line lessons from task execution (max 12); read before each task, extended after it; promoted to AGENTS.md or the design documents only with owner approval |
| docs/DECISIONS.md | Confirmed, proposed, open and deferred decisions; assumptions; which optional documents were added and why |
| docs/TASKS.json | Machine-readable plan and status; schema in planning.md. It is the plan; there is no separate roadmap |
| docs/templates/TASK_RECORD.md, ADR.md | Short task record; architecture decision record |
| docs/evidence/STARTER_VERIFICATION.md | Actual baseline checks and unresolved issues, not task completion |
| tools/check_repository.py or equivalent | Deterministic plan and record checks and their tests |
| tools/project_status.py (optional copy) | One-screen status: phase, next eligible task, blockers, open questions, latest decisions |

Add when appropriate, not by default:

| Path | Add when |
|---|---|
| docs/adr/ | A significant, hard-to-reverse decision is accepted or proposed |
| .github/pull_request_template.md and CI config | The owner uses a hosted workflow; defer CI explicitly if the provider is undecided |
| Source, config, tests, fixtures | A minimal runnable skeleton is feasible, with synthetic data and initial checks. Keep product tasks unimplemented |
| Optional documents | Their trigger in [documentation-policy.md](documentation-policy.md) is true |

For a project with a user interface, add one rule to `AGENTS.md`: UI work uses only the tokens and components in `docs/UX.md`, and a new color, size or component is a decision row first.

Use templates as starting points, not final documents. Replace tokens (`{{PROJECT_NAME}}`, `{{PROJECT_SLUG}}`, `{{TASK_PREFIX}}`, etc.), delete sections that would only hold template wording, and adapt actual commands. In the final repository every reference must point to an existing file or clearly describe a planned output. Include at most one concrete example of task-record quality, labeled illustrative and not real evidence, and only when the owner is new to the record format. Do not carry over material from any other project or example.

## Delivery and verification

Use actual stack checks if tools and dependencies are available. If offline or dependency installation is blocked, verify plan and docs with lightweight tools, report build NOT RUN and put install, lockfile and validation in first tasks. Avoid claiming a generated app is runnable until tested. Never fabricate CI, benchmarks, proof of concept, license approval or external publication. Inspect repo status, archive integrity and bundle clone. Preserve dotfiles in ZIP; exclude `.git`, secrets and generated artifacts. The initial commit is a baseline-only commit; all tasks remain TODO. Create an honest local identity such as `Project Architect <project-architect@example.invalid>` only in the newly generated repo if Git needs it. No remote unless explicitly requested and supported.
