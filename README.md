# Project Architect

An agent-neutral Agent Skill that turns rough software ideas and existing repositories into well-planned, agent-ready projects, with collaborative discovery, disciplined one-task-at-a-time development and a short, honest record for every task. Generated documentation is kept lean: only documents a reader will use, each updated when it matters.

**Version:** 1.1.0 · **License:** [MIT](LICENSE) · **Status:** [checks pass locally; no agent client has been tested](VERIFICATION.md)

## What it does

1. Clarifies the problem, users, requirements and constraints with focused questions.
2. Investigates high-risk assumptions and compares practical alternatives before choosing a stack.
3. Designs the MVP, architecture, data model, interfaces, security and testing strategy.
4. Breaks the work into small, dependency-ordered tasks with acceptance criteria and gates.
5. Generates a pre-development repository: `AGENTS.md`, a project-specific task skill, documentation, backlog, tests and Git scaffolding.
6. Verifies what it can, delivers the result and stops before implementing features.
7. Analyzes, audits, adopts and replans existing projects without rewriting them or losing history.

It is a set of instructions and resources, not a program: no API, server or runtime of its own. The agent decides what it can do, and the skill adapts to three [capability tiers](SKILL.md#0-capability-tiers):

| Tier | The agent can | Result |
| --- | --- | --- |
| chat | Read the skill | Plans and file contents as text; generation and checks reported NOT RUN |
| files | Also write files | Plans, new starter repositories, approved adoption documents |
| shell | Also run commands and Git | Everything above plus real PASS/FAIL checks, local Git history and archives |

## Quick start

1. Install the **whole directory**, not just `SKILL.md`, by following the page for your client in [adapters/](adapters/README.md) (Codex, Claude Code, ChatGPT, or any other agent).
2. Open your agent and send:

```text
Use the project-architect skill.
I want to build a local-first resume generator that produces LaTeX and PDF.
Refine my idea with questions, recommend an architecture, and prepare the
initial agent-ready repository. Do not implement roadmap features.
```

To work with the whole team (business analyst, product manager, architect, UX designer, developer, QA), ask the skill to act as the project team; see [Working as a team](docs/TEAM.md).

If your client has no skill support, say `Read and follow project-architect/SKILL.md and its supporting resources.` instead. All prompts for every stage are in the [prompt library](docs/PROMPTS.md).

## Choose an operating mode

The skill infers the mode from your request. Existing repositories are read-only until you approve an exact diff.

| Mode | Output |
| --- | --- |
| Greenfield | Idea, architecture, backlog and an isolated starter repository |
| Brownfield | Read-only current-state analysis and an approved adoption plan |
| Feature planning | Impact analysis, specification and tasks for a feature |
| Engineering audit | Evidence-based findings and a remediation plan (read-only) |
| Modernization | Incremental refactor or migration plan with rollback gates |
| Replanning | Revised decisions and backlog, preserving IDs and history |

## Documentation

| I want to... | Read |
| --- | --- |
| Install the skill in my agent | [adapters/](adapters/README.md), [installation](docs/INSTALLATION.md) |
| Copy a prompt for my stage | [Prompt library](docs/PROMPTS.md) |
| Understand how the skill works | [Skill architecture](docs/ARCHITECTURE.md) |
| See what a generated project looks like | [Generated repository](docs/GENERATED_REPOSITORY.md), [golden example](examples/golden/) |
| Work with the team of roles | [Working as a team](docs/TEAM.md) |
| Use it on an existing codebase | [Existing project guide](docs/EXISTING_PROJECT_GUIDE.md) |
| Fix a problem | [Troubleshooting](docs/TROUBLESHOOTING.md) |
| Know what has and has not been tested | [Verification](VERIFICATION.md), [compatibility](docs/COMPATIBILITY.md) |
| Maintain or publish the skill | [Maintenance](docs/MAINTENANCE.md), [publishing](docs/PUBLISHING.md), [contributing](CONTRIBUTING.md) |

## Workflow

```mermaid
flowchart TD
  A[New idea] --> B[Discovery and questions]
  X[Existing project] --> Y[Read-only analysis and baseline]
  Y --> B
  B --> C[Feasibility and decisions]
  C --> D[Architecture and MVP]
  D --> E[Granular task backlog]
  E --> F[New starter or approved adoption branch]
  E --> P[Plan or audit only]
  F --> G[Verification and handoff]
  G --> H[Separate project task skill]
```

The generated repository has its own instructions. Each task requires tests, a Conventional Commit and an engineering record explaining decisions, alternatives, practices, patterns, security, actual verification and lessons. The task agent stops after every task for review.

## Repository layout

| Path | Purpose |
| --- | --- |
| [`SKILL.md`](SKILL.md) | The skill: modes, capability tiers and gated steps |
| [`skills/`](skills/) | Team personas: business analyst, product manager, architect, UX designer, developer, QA, DevOps/security; see [working as a team](docs/TEAM.md) |
| [`references/`](references/) | Discovery, planning, engineering policy, output contracts, team framework and per-role playbooks |
| [`evals/`](evals/) | Exams for the team: a planted-defect app for QA and a stakeholder simulator for the Business Analyst; results in `docs/evals/` |
| [`assets/`](assets/) | Templates for generated projects and an illustrative task record |
| [`adapters/`](adapters/) | Per-client install and invocation notes |
| [`scripts/`](scripts/) | Standard-library checkers for generated projects and for this skill |
| [`examples/`](examples/) | Example prompts and a validated golden generated repository |
| [`docs/`](docs/) | Guides, change records and compatibility results |
| [`AGENTS.md`](AGENTS.md) | Rules for agents maintaining this repository (not generated projects) |

## Verify locally

Python 3.11 or newer; no dependencies. From the repository root:

```bash
python scripts/test_checker.py
python scripts/test_check_skill.py
python scripts/test_check_doc_freshness.py
python scripts/test_analyze_trial.py
python scripts/check_skill.py
python scripts/check_repository.py examples/golden --baseline
```

For a project the skill generated, run `python scripts/check_repository.py /path/to/project --baseline` (new projects, all tasks TODO) or `--brownfield` (adopted projects; see the [existing project guide](docs/EXISTING_PROJECT_GUIDE.md)). Add `--skill-dir <dir>` when the task skill copy lives outside `.agents/skills`. To see whether a long-running project's design documents have fallen behind its tasks, run `python scripts/check_doc_freshness.py /path/to/project` (needs full Git history; a warning is a prompt to review, not a failure).

Structural checks do not prove architecture quality, security, CI results, owner acceptance or agent compliance.

## License

[MIT](LICENSE). See [licensing](docs/LICENSING.md) for reuse of the skill and templates and considerations for generated projects. Report security issues as described in [SECURITY.md](SECURITY.md).
