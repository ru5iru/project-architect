# Prompt library

Copy-and-paste prompts for every stage of the skill. This is the only place prompts are maintained; other documents link here. The prompts use a fictional resume generator as a running example, so replace its details with your own. You do not need every prompt or to repeat information the agent already has. Start with scenario 1 for a rough idea, or scenario 6 if the requirements are already approved. For an existing repository use scenarios 11 to 16.

## Before you start

The skill is a workflow, not a command, so each prompt begins with a plain sentence naming it. That sentence works in any agent that can read the skill. Install the skill first (see [adapters](../adapters/README.md)), and open the **target project** in your agent when working on an existing repository.

| Your agent | Opening line to use |
| --- | --- |
| Installed in a client that discovers skills | `Use the project-architect skill.` (some clients also accept their own invocation syntax, such as `$project-architect`; see the [adapter](../adapters/README.md) for your client) |
| Skill files attached or in the workspace but not installed | `Read and follow project-architect/SKILL.md and its supporting resources.` Adjust the path to where the directory is. |

### If you have no file or shell access

The skill states its capability tier before it starts (see [SKILL.md](../SKILL.md)). In a chat-only session, add this to any planning prompt:

```text
I have no file or shell access in this session. Provide plans and complete
file contents as text, and report generation and verification as NOT RUN.
```

Repository generation needs file tools; verification, Git artifacts and archives need a shell.

## Scenario index

| Scenario | Use when you want to... |
| --- | --- |
| [1. Explore a rough idea](#1-explore-a-rough-idea) | Refine a new idea collaboratively |
| [2. Answer questions and settle decisions](#2-answer-questions-and-settle-decisions) | Respond to discovery questions and get recommendations |
| [3. Compare architectures and check feasibility](#3-compare-architectures-and-check-feasibility) | Resolve a risky technology decision |
| [4. Produce a plan only](#4-produce-a-plan-only) | Review scope, architecture and backlog without generating files |
| [5. Resume or revise a plan](#5-resume-or-revise-a-plan) | Continue from earlier decisions or change a requirement |
| [6. Generate the approved initial repository](#6-generate-the-approved-initial-repository) | Receive the complete pre-development baseline |
| [7. Delegate the entire planning workflow](#7-delegate-the-entire-planning-workflow) | Get a one-shot result using documented assumptions |
| [8. Review the generated baseline](#8-review-the-generated-baseline) | Check quality before starting development |
| [9. Start sequential development](#9-start-sequential-development) | Switch to the generated project's task skill |
| [10. Review and continue development](#10-review-and-continue-development) | Review a task, resume a blocker or select the next eligible task |
| [11. Adopt an existing project](#11-adopt-an-existing-project) | Assess an existing repo and propose agent-ready documentation |
| [12. Apply approved adoption changes](#12-apply-approved-adoption-changes) | Safely merge the agreed docs and tooling into an existing repo |
| [13. Plan a feature](#13-plan-a-feature) | Design new functionality without implementing it |
| [14. Audit an existing project](#14-audit-an-existing-project) | Identify evidence-backed risks without editing |
| [15. Plan modernization](#15-plan-modernization) | Plan refactoring, upgrades and migrations |
| [16. Revise an existing roadmap](#16-revise-an-existing-roadmap) | Change the plan while preserving IDs and accepted work |
| [17. Work with the project team](#17-work-with-the-project-team) | Talk to a business analyst, architect and other roles instead of one planner |

## New-project scenarios

### 1. Explore a rough idea

Use this when you only have a problem or concept. Let the agent ask questions before selecting technologies.

```text
Use the project-architect skill.

My idea is to build a tool that generates ATS-friendly resumes in LaTeX
from content supplied by the user.

Help me refine the idea. Identify the target users, core problem, valuable
features, possible non-goals and major technical risks. Suggest a practical
MVP and ask only the most important unanswered questions. Explain the
trade-offs and your recommended defaults.

Keep a decision ledger of confirmed, proposed, open and deferred choices.
Do not generate a repository or implement features yet.
```

**Expected result:** a refined concept, recommendations and focused questions, not a prematurely selected stack.

### 2. Answer questions and settle decisions

Continue in the same planning conversation. Supply your actual answers; the following is a concrete example.

```text
Continue with the project-architect workflow. Here are my decisions:
- Platform: desktop-installable, preferably browser-only.
- AI: none; deterministic processing only.
- Input: pasted text, TXT files and manual entry.
- Editing: structured resume editor and direct LaTeX source editing.
- Storage: local persistence, no accounts or cloud sync.
- Templates: multiple ATS-friendly designs.
- Output: PDF and editable TEX files.

Update the decision ledger. Recommend a suitable MVP and explain any
conflicts or limitations. Ask only questions that materially affect scope,
architecture or risk. Do not ask me to repeat confirmed answers.
Do not generate the repository yet.
```

**Expected result:** consolidated requirements, non-goals, architecture recommendations and remaining decisions.

### 3. Compare architectures and check feasibility

Use this before committing to an uncertain or expensive technical choice.

```text
Use the project-architect skill.

Using the confirmed requirements for my resume generator, compare a
browser-only PWA with a native desktop application for offline LaTeX
compilation. Investigate viable compiler options using current official
documentation when available.

Compare complexity, offline support, package and font compatibility,
privacy, security, licensing, performance and maintainability. Recommend
the simplest viable approach and explain why. Separate verified facts
from assumptions and list the sources and remaining unknowns.

Define a small proof-of-concept milestone with explicit pass/fail criteria
before dependent feature tasks. Plan the experiments; do not execute
product implementation tasks or generate the repository yet.
```

**Expected result:** a comparison, recommendation and measurable feasibility gate. Research does not establish that the proposed compiler has actually been tested.

### 4. Produce a plan only

Use this when you want to review the technical plan before creating any repository.

```text
Use the project-architect skill.

Using our confirmed requirements and decision ledger, finalize the
project plan only. Include:
- Product specification, MVP requirements and non-goals.
- Architecture, technology stack and alternatives with rationale.
- Data model, interfaces, security, privacy and deployment approach.
- Testing strategy and feasibility gates.
- A granular dependency-ordered implementation roadmap with stable task
  IDs, deliverables, acceptance criteria and verification steps.

Map every MVP requirement to one or more tasks. Split unrelated work
into independently verifiable tasks. Identify the first eligible task.
List assumptions and unresolved decisions explicitly. Do not create
repository files, run development tasks or write feature code yet.
```

**Expected result:** a reviewable technical plan and backlog. Repository generation is deferred until explicitly requested.

### 5. Resume or revise a plan

In a new conversation, attach or provide the previous decision ledger, requirements and roadmap. If continuing in the same conversation, refer to the existing decisions.

```text
Use the project-architect skill.

Resume planning from the decision ledger and project plan I have provided.
Preserve all confirmed decisions except the following change: the resume
generator must work offline after its initial installation.

Assess how this affects architecture, dependencies, storage, security,
testing, feasibility gates and the implementation backlog. Identify any
newly affected decisions, explain trade-offs, and update only the affected
parts of the plan. Keep unaffected requirements and stable task IDs.
Ask me only about material unresolved choices. Do not overwrite an
existing repository or implement any development tasks.
```

**Expected result:** an updated plan with an explicit change-impact analysis. If prior documents are unavailable, supply them rather than expecting the agent to reconstruct them from memory.

### 6. Generate the approved initial repository

Use this after the MVP and architecture are approved. In a new session, provide the approved planning documents as well.

```text
Use the project-architect skill.

The MVP, requirements and architecture in the supplied plan are approved.
Generate the complete agent-ready initial repository in a new directory.

Include only the lean core set: README, AGENTS.md, the project-specific
task SKILL.md, the project specification, architecture, decision log,
the machine-readable task backlog, and the task-record and ADR templates.
Add an optional document (data model, interface contracts, security,
test strategy, release, third-party) only if its trigger applies, and
say which trigger in the decision log.

Include minimal starter source code, configuration, synthetic fixtures,
tests and CI appropriate for the chosen stack. Require one task at a
time, short-lived task branches, Conventional Commits and a meaningful
short task record for every task. Keep every task TODO.

Validate the baseline, document actual checks and blockers, and provide
setup instructions, the first eligible task and a downloadable ZIP plus
a local Git bundle if supported. Do not implement roadmap features,
create a remote repository, push, publish or merge anything.
```

**Expected result:** the pre-development repository, its verification evidence and a handoff to the generated task agent. See [Generated repository anatomy](GENERATED_REPOSITORY.md).

### 7. Delegate the entire planning workflow

Use this if you prefer fewer conversational turns and accept reasonable, documented assumptions.

```text
Use the project-architect skill.

I want to build a personal expense tracker for one user. It should work
locally, support manual transactions and CSV import, and export backups.
No accounts or cloud services are needed.

Run the full idea-to-repository workflow in one pass. Choose the simplest
reasonable architecture and MVP, explain your choices, and label all
assumptions. Do not ask questions unless an unresolved decision makes a
responsible plan impossible. Place uncertain high-risk choices behind
explicit feasibility or owner-approval gates.

Create the complete agent-ready starter repository with project-specific
lean documentation, small dependency-ordered tasks, task skill, Git rules,
task records, tests and verification evidence. Keep all tasks TODO.
Return the artifacts and limitations; do not implement product features
or perform remote Git actions.
```

**Expected result:** a baseline based on explicitly delegated choices, or a conditional plan if a critical uncertainty prevents safe finalization. Use collaborative discovery instead when the decisions have significant cost or risk.

### 8. Review the generated baseline

Use the generated repository as input and run this before approving development. This is a review request, not a task-execution request.

```text
Review the initial repository generated by project-architect against
its approved requirements, repository contract and engineering policy.
Inspect the actual files and run the available baseline checks.

Verify that every task is TODO, dependencies are valid and acyclic, MVP
requirements are traceable, documentation and commands match the files,
the root and discoverable task skills are identical, and no required
templates contain unresolved placeholders. Check that risky technical
assumptions have early feasibility gates and that the archive contains
no secrets, private fixtures, caches or build artifacts.

Report actual PASS, FAIL and NOT RUN checks, findings, remaining risks
and suggested corrections. Do not modify files, start development,
commit or merge changes without my approval.
```

**Expected result:** a baseline review report with observed evidence, not a claim that the application is finished or secure. See [Verify locally](../README.md#verify-locally).

### 9. Start sequential development

**Switch to the generated project directory first.** The planning skill is finished; use the project's own `AGENTS.md`, `SKILL.md`. Do not execute the following prompt in the Project Architect skill repository.

```text
Read AGENTS.md and SKILL.md in this generated
project. Follow the project's task-execution skill and inspect Git status,
the accepted main branch and docs/TASKS.json.

Implement only the first eligible task, or resume the existing active
task. Verify prerequisites, create or reuse the dedicated task branch,
implement the smallest complete solution, add relevant tests and run
all applicable acceptance and quality checks.

Complete docs/evidence/<TASK-ID>.md briefly: what changed and why, the
exact test results, what you observed using it through its real entry
point, stand-ins left behind and the design documents you updated.
Add a decision or a risk only if the task produced one.

I authorize local task-branch commits using Conventional Commits and a
Task: <ID> trailer. Do not push, open a PR, merge, publish or begin another
task without my approval. Report the branch, commit, tests, documentation,
local acceptance, integration status and blockers. Stop for review.
```

**Expected result:** one task implemented or a documented blocker; local acceptance is distinct from owner approval, CI and integration into `main`.

### 10. Review and continue development

Use these prompts in the generated project, not the planning skill repository.

**A. Review the current task before integration:**

```text
Review the current task branch against its task acceptance criteria and
project AGENTS.md. Inspect the actual diff, task record,
tests, security considerations and Conventional Commit. Run the relevant
checks and report observed results and remaining risks. Distinguish local
acceptance from owner review, CI and integration. Do not merge, push or
start the next task. Stop for my review.
```

**B. Resume a blocked or incomplete task:**

```text
Follow AGENTS.md and SKILL.md. Inspect the active task and its existing
branch and engineering record. Investigate the documented blocker within
that task's scope. Preserve existing work and record attempted fixes and
actual verification results. If owner approval or an unavailable dependency
is required, stop and explain the blocker. Do not bypass checks or start
another task. Local task-branch Conventional Commits are authorized;
remote actions and integration are not.
```

**C. Start the next task after the previous task is accepted on main:**

```text
Follow AGENTS.md and SKILL.md. Confirm that the previous task has actually
been accepted and integrated into main, and verify that all prerequisites
for the next eligible task are satisfied. If not, stop and report what
is missing.

Implement exactly one eligible task. Follow the project's Git, testing,
security and task-record requirements. Local task-branch
Conventional Commits are authorized. Report actual results and stop for
owner review; do not push, merge or automatically continue.
```

**Expected result:** controlled, one-task-at-a-time development with a growing engineering knowledge base. Only the owner authorizes integration; an agent must not claim that CI, review or merge occurred without evidence.

## Existing project scenarios

Open the existing project in your agent first, not the skill repository. Specify the target root/module when ambiguous. Inspect applicable existing instructions and dirty state. The following planning prompts do not authorize source changes, repository initialization, remote actions or unsafe tests. Review a proposed plan before applying any changes.

### 11. Adopt an existing project

Use when a repository already exists and you want it to follow the agent-driven engineering workflow.

```text
Use the project-architect skill.
Operate in brownfield mode on the existing repository in the current
workspace. Inspect its instructions, Git state, architecture, source,
dependencies, tests, CI, docs and current task tracker. Do not modify files.
Ask focused questions about my goals and constraints. Identify implemented,
partial, absent and unknown capabilities using file/symbol evidence.
Propose a current-state report, gap analysis, granular backlog and the
AGENTS.md, task skill, engineering/Git standards, task records and technical
docs needed for adoption. Preserve existing history, task IDs and evidence;
reuse existing docs rather than replacing them blindly. Inspect test commands
before proposing safe baseline checks. No unsafe execution or installation.
Show the exact proposed file changes and merge strategy for my approval.
Do not implement features, reinitialize Git or apply changes yet.
```

**Expected:** evidence-backed as-is architecture, questions, proposed documentation and tracker changes, and a prioritized plan. The working tree remains unchanged.

### 12. Apply approved adoption changes

Use after reviewing the proposal from scenario 11; replace scope with the exact approved changes if necessary.

```text
Use the project-architect skill.
I approve the proposed documentation-only adoption changes. Apply only
those changes in the existing repository, on a short-lived adoption branch
from the agreed accepted base. Stop if conflicting dirty changes exist.
Merge instructions and documentation carefully; preserve source behavior,
existing tests, CI, Git history, tracker IDs, statuses and task records.
New tasks start TODO. Run the agreed safe checks and document baseline
failures separately from regressions. Local Conventional Commits are
authorized. Do not push, merge, change remotes or start implementation.
Show the diff, verification, limitations and next eligible task; stop.
```

**Expected:** reviewable documentation/tooling change and evidence; no product feature change. Authorize review/merge separately.

### 13. Plan a feature

Use for new functionality in an existing application, even if not yet adopted.

```text
Use the project-architect skill.
Plan a new feature for the existing project: add resume version comparison
so a user can compare two saved versions before restoring one.
Inspect relevant code, data models, interfaces, tests and conventions.
Ask focused questions about expected behavior, constraints and edge cases.
Compare practical implementation options, identify affected components,
compatibility, data changes, security and regression risks. Define measurable
acceptance criteria and small dependency-ordered tasks with tests and gates.
Preserve existing task IDs and completed work. Propose the roadmap additions
for approval. Do not modify files or implement the feature yet.
```

**Expected:** feature specification, impact analysis, alternatives and traceable tasks. Apply the approved plan only on a separate instruction.

### 14. Audit an existing project

Use for architecture, maintainability, security or quality assessment.

```text
Use the project-architect skill.
Perform a read-only engineering audit of the existing repository. Evaluate
architecture, maintainability, security, performance, accessibility,
dependencies, tests, docs, Git practices and deployment where applicable.
Cite relevant files/symbols or observed checks; distinguish verified findings
from suspected or unassessed issues. Do not expose secrets, run unsafe scripts,
install packages, contact production services or modify any files.
Rank findings by impact, severity and effort, explain the evidence, and
propose small remediation tasks with acceptance and verification criteria.
Report limitations and ask only material questions. Do not remediate issues.
```

**Expected:** read-only findings with evidence, severity, uncertainty and practical remediation plan. No writes, commits or scans outside the authorized scope.

### 15. Plan modernization

Use for refactoring, framework upgrades, legacy replacement or migrations.

```text
Use the project-architect skill.
Plan incremental modernization of the existing project. My goal is to
reduce coupling and make future changes safer without breaking current users.
Inspect the as-is architecture, code paths, dependency versions, tests and
known constraints. Compare keeping the current design, incremental change
and a rewrite; recommend the smallest viable approach. Ask material questions.
Plan characterization tests before risky changes, compatibility invariants,
migration stages, backup/restore rehearsal, rollout, rollback and stop/go gates
where relevant. Split the work into small dependency-ordered tasks with
measurable acceptance criteria. Preserve existing behavior and task history.
Do not upgrade dependencies, migrate data, modify files or implement yet.
```

**Expected:** as-is/to-be plan, risk and compatibility analysis, regression tests and reversible staged roadmap. A rewrite requires separate justification and approval.

### 16. Revise an existing roadmap

Use when development has started or accepted requirements have changed.

```text
Use the project-architect skill.
Replan the existing project based on this change: defer cloud synchronization
and prioritize offline backup/restore. Read the accepted decision ledger,
current tracker, roadmap, active task and relevant engineering records.
Show the before/after requirements, affected tasks, risks and alternatives.
Preserve every existing task ID, accepted record and non-TODO task; new tasks
start TODO with new IDs. Propose supersession of obsolete unstarted tasks
without deleting history, and keep dependencies valid. Do not bypass blockers
or force a tracker migration. Show the proposed backlog diff and verification
approach for approval. Do not write files or implement changes yet.
```

**Expected:** reviewable decision/backlog diff. For canonical brownfield plans, compare the approved revision with the pre-change JSON using the optional previous-plan checker. Apply only approved changes; preserve records and integration state.

## Team scenarios

### 17. Work with the project team

Use this when you want to be interviewed and to discuss choices with specialist roles. See [Working as a team](TEAM.md).

```text
Use the project-architect skill.

I want to build <rough idea>.

Act as the project team. Start with the business analyst and interview me
one question at a time, each with your recommendation, alternatives and room
for my own answer. Record my answers in the project folder as we go. Ask me
before choosing a stack or a diagram format. External skills: developer, use
<skill name> if it is installed.
```

To continue later: `Use the project-architect skill and resume this project.` To call a role directly: `Architect, let's choose the stack now.`
