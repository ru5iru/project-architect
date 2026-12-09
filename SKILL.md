---
name: project-architect
description: Refine a software project idea through focused questions, feasibility research and architectural trade-offs; turn approved requirements into a granular dependency-ordered implementation plan and a verified pre-development Git repository with AGENTS.md, a task-execution skill, engineering learning records, tests and documentation. Use for planning a new app, tool, service, library or system, or preparing an agent-ready starter repository from an idea.
---

# Project Architect

Guide the owner from a rough idea to a complete, project-specific pre-development repository. Optimize for sequential coding-agent implementation, maintainability, learning, and honest verification. Do not implement the product's roadmap tasks as part of planning. Do not assume the technology stack, platform, AI requirement, persistence or deployment from any previous example.

## Workflow and gates

Maintain a concise decision ledger across turns: requirement/decision, status (confirmed/proposed/open/deferred), rationale, source (owner/research/assumption). Reuse answers already given. Ask only unresolved questions that materially affect scope, architecture, cost or risk. Never make the owner repeat an answer. If context is lost, use the latest user-provided decision ledger, not invented memory.

### 1. Discover and refine

Read [discovery.md](references/discovery.md). First restate the problem, users, outcome and understood constraints; propose a small initial product and highlight material alternatives. Ask a short batch of high-impact questions (normally 3–6, fewer if possible). Explain trade-offs and give recommended defaults where useful. Iterate as needed, not a fixed questionnaire. Explicitly identify non-goals and distinguish user requirements from your suggestions. Do not promise future background work.

### 2. Establish feasibility and decisions

Read [planning.md](references/planning.md). Verify uncertain/current technical facts using available authoritative sources; inspect current official documentation for candidate tools, APIs, licenses and compatibility. Record URLs, access dates, evidence limitations and decisions. If web/tools are unavailable, mark verification pending rather than inventing it. Identify the highest-risk assumption and put a small proof of concept before dependent feature work. Compare at least one realistic simpler alternative when a significant technology choice is open. Default to the simplest architecture that meets confirmed requirements.

Present the consolidated MVP, constraints, non-goals, open risks and recommended architecture. Request owner confirmation only on materially unresolved decisions when interactive; do not require redundant confirmation when the user has approved the plan, provided sufficient requirements and requested the repo, or explicitly delegated choices. If user requests a one-shot plan, use labeled assumptions and defer irreversible choices to explicit task gates. Do not silently turn assumptions into facts. If a critical decision blocks architecture, provide a conditional plan rather than a falsely finalized one.

### 3. Design and decompose

Use [planning.md](references/planning.md) to write the requirements, system design, interfaces, data lifecycle, test/security/release plans and decision records. Use a stable project prefix and sequential IDs (e.g. APP-001). Break work into independently verifiable, narrowly scoped tasks: one contract, transformation, component, integration or investigation per task; split any item with unrelated outcomes. Avoid arbitrary task counts, trivial busywork and speculative abstractions. Include dependencies, explicit deliverable, acceptance checks, test approach, risk/approval gates, and phase. Prefer a dependency graph plus a stable topological order. Place feasibility, bootstrap and supply-chain checks early. Every required MVP behavior must map to one or more tasks and acceptance checks. Every task starts TODO.

### 4. Generate the baseline

Read [repository-contract.md](references/repository-contract.md) and [engineering-policy.md](references/engineering-policy.md). Create a new isolated directory; never overwrite a user's existing repository or touch unrelated files. Generate project-specific Markdown and machine-readable backlog. Use [templates](assets/templates/) as starting points, replacing placeholders and specializing examples, paths, commands and policies. Copy and customize `AGENTS.md`, root `SKILL.md`, and `.agents/skills/<project>-task/SKILL.md` (byte-identical copies of the task skill). The generated task skill implements one task and stops; it is not this planning skill. Include the mandatory engineering record template and ADR template; do not create fake completed records. Include minimal runnable starter code, configuration, synthetic fixtures, tests and CI only as appropriate for the chosen stack. If dependencies cannot be resolved or architecture needs a gate, use honest minimal scaffolding and make the missing work an explicit task. Do not implement features, mark tasks DONE, or provision external infrastructure by default.

If Python is available, copy `scripts/check_repository.py` into generated `tools/check_repository.py` (or implement an equivalent native validator) and integrate into the repository's quality commands. Also supply the checker tests or equivalent. Never add a runtime dependency merely to run a development-time checker; document tooling requirements.

### 5. Verify and deliver

Run the baseline checker, available stack checks, relevant tests, and Git whitespace checks. Confirm all tasks TODO, all dependencies valid/acyclic, requirements traceable, skill copies equal, no unresolved required template tokens, no secrets or private fixtures, and docs/commands consistent with actual files. Inspect archive contents, including dotfiles. Report real PASS/FAIL/NOT RUN with commands and environment in `docs/evidence/STARTER_VERIFICATION.md`. Fix issues in the baseline only; do not silently perform roadmap tasks. If unavailable, document limitations and remediation tasks. A checker validates structure, not technical correctness.

When explicitly asked for a starter repository, creating a new local Git history and ZIP is part of the output; use an honest dedicated baseline identity if needed, not the owner's fabricated identity. Never modify global Git settings, push, create a remote, publish or merge user work without authorization. Optionally create a Git bundle containing the baseline commit; verify it can be cloned. ZIP only intended source/docs/config, not `.git`, credentials, caches, dependencies or build outputs. Verify exact artifact paths before linking. If file generation tools are unavailable, provide complete file contents in a supported format and be explicit about the limitation.

Deliver a concise summary of confirmed decisions, scope, phase/task counts from the actual backlog, repository links, key docs, first eligible task, setup commands, a short agent invocation, test results and remaining blockers. Do not drown the owner in the entire roadmap in chat if the artifact contains it. Stop at the pre-development baseline.

## Quality bar

- No universal stack assumptions, unverified claims, invented tests, fabricated research, hidden external services or unsafe remote Git actions.
- Each generated project is self-contained: no references to unavailable planning skill resources or example project names.
- Each task has a learning record covering actual best practices, decisions and alternatives, design patterns, failure modes/vulnerabilities, observed tests, transferable lessons and unresolved risks. Required even for research/docs/blocked tasks.
- Keep task acceptance separate from integration approval. Owner controls review and merge; agents never begin dependent work before the predecessor is accepted on main.
- Prefer documented trade-offs over pattern cargo cults; smaller tasks over broad feature tickets; working verified foundations over decorative starter code.
