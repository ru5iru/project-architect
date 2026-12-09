# Usage guide

## 1. Start with an idea

```text
$project-architect
I want to build [idea]. Help me refine it, ask focused questions and suggest improvements.
Plan the architecture and generate the initial repository only after the major decisions are settled.
```

Provide known constraints such as platform, budget, deadline, data sensitivity, preferred language and expected users. The skill should not require you to choose a stack before discussing the problem.

## 2. Refine requirements together

Answer the high-impact questions. Ask for recommendations when undecided, for example: “Compare browser-only and desktop packaging; recommend the simpler option.” Confirm MVP scope, non-goals, material decisions and any deferred risks. Ask the agent to retain a decision ledger so you can resume the session later.

If you want a one-shot plan, explicitly delegate choices: “Make reasonable assumptions, list them, and gate unresolved high-risk decisions.” If you want planning only, state that; no repository should be generated unnecessarily.

## 3. Request the baseline

```text
The MVP and architecture are approved. Generate the initial repository using the
project-architect skill, including a granular dependency-ordered backlog, complete
technical documentation, AGENTS.md, task SKILL.md, test scaffolding, and a verified
ZIP and Git bundle if supported. Keep all implementation tasks TODO.
```

Review assumptions, the first eligible task, verification output and unresolved dependencies. Do not treat a scaffold as a finished application or a structural PASS as a security audit.

## 4. Switch to the project's task agent

Open the generated project, not this skill repository. Give its coding agent the generated `docs/AGENT_START_PROMPT.md` or say:

```text
Read AGENTS.md and SKILL.md in this project. Implement only the next eligible task.
Follow the Git and verification gates, create the engineering learning record,
and stop for owner review before proceeding.
```

A local task commit is not necessarily integrated. Check the learning record, tests, CI and review state; authorize integration separately. Resume only after prerequisites are accepted. Significant architectural changes should have an ADR and owner approval.

## 5. Review quality

Check that the generated plan actually covers MVP requirements, that risky investigations precede dependent work, and that tasks are independently verifiable. Verify setup commands on your system. Read [evaluation scenarios](../references/evaluation.md) for manual acceptance tests. See [examples](../examples/README.md) for sample prompts and expected behavior.

## 6. Work on an existing project

For an existing codebase, invoke the same skill from the target repo with an explicit goal (adoption, feature planning, audit, modernization or replanning). Read-only investigation is the default; no edits until the owner approves the exact planning/adoption scope. Preserve existing tracker IDs, evidence, history, source behavior and conventions. The new-project all-TODO gate applies only to greenfield; new tasks in an existing plan also start TODO, but historical work is preserved. See [existing project guide](EXISTING_PROJECT_GUIDE.md) and the [README prompts](../README.md#existing-project-scenarios) for exact copy-paste scenarios.
