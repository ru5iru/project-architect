# Usage guide

How to work with the skill from idea to a running development loop. Every stage has a ready-to-paste prompt in the [prompt library](PROMPTS.md); this page explains when to use each and what to check. Examples assume the opening line `Use the project-architect skill.`, which works in any client (see [adapters](../adapters/README.md)).

## 1. Start with an idea

Use [scenario 1](PROMPTS.md#1-explore-a-rough-idea). Give known constraints such as platform, budget, deadline, data sensitivity, preferred language and expected users. You do not need to choose a stack first; the skill should discuss the problem before the technology.

## 2. Refine requirements together

Answer the high-impact questions ([scenario 2](PROMPTS.md#2-answer-questions-and-settle-decisions)). Ask for recommendations when undecided, and use [scenario 3](PROMPTS.md#3-compare-architectures-and-check-feasibility) for risky technology choices. Confirm the MVP, non-goals and any deferred risks, and keep a decision ledger so you can resume later ([scenario 5](PROMPTS.md#5-resume-or-revise-a-plan)).

- Want a one-shot result? Delegate explicitly with [scenario 7](PROMPTS.md#7-delegate-the-entire-planning-workflow); choices are made and listed as assumptions.
- Want planning only? Use [scenario 4](PROMPTS.md#4-produce-a-plan-only); no repository is generated.

## 3. Request the baseline

Once the MVP and architecture are approved, use [scenario 6](PROMPTS.md#6-generate-the-approved-initial-repository). Review the assumptions, the first eligible task, the verification output and any unresolved dependencies. A scaffold is not a finished application, and a structural PASS is not a security audit. Review it with [scenario 8](PROMPTS.md#8-review-the-generated-baseline) before development.

For what you should see in the result, read [generated repository](GENERATED_REPOSITORY.md) and the [golden example](../examples/golden/).

## 4. Switch to the project's task agent

Open the generated project, not this skill's repository, and use [scenario 9](PROMPTS.md#9-start-sequential-development) with the project's own `AGENTS.md`, `SKILL.md` and `docs/AGENT_START_PROMPT.md`. A local task commit is not an integrated one: check the learning record, tests, CI and review state, and authorize integration separately. Continue with [scenario 10](PROMPTS.md#10-review-and-continue-development) only after the previous task is accepted. Significant architecture changes need an ADR and owner approval.

## 5. Review quality

Check that the plan covers the MVP requirements, that risky investigations come before dependent work, and that tasks are independently verifiable. Run the setup commands on your own machine. The [evaluation scenarios](../references/evaluation.md) give manual acceptance tests, and [examples](../examples/README.md) show expected behavior.

## 6. Work on an existing project

Invoke the skill from the target repository with an explicit goal: adoption ([scenarios 11 and 12](PROMPTS.md#11-adopt-an-existing-project)), feature planning ([13](PROMPTS.md#13-plan-a-feature)), audit ([14](PROMPTS.md#14-audit-an-existing-project)), modernization ([15](PROMPTS.md#15-plan-modernization)) or replanning ([16](PROMPTS.md#16-revise-an-existing-roadmap)). Investigation is read-only until you approve an exact scope. Existing IDs, evidence, history, source behavior and conventions are preserved. See the [existing project guide](EXISTING_PROJECT_GUIDE.md).

## If something goes wrong

See [troubleshooting](TROUBLESHOOTING.md).
