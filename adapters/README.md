# Client adapters

Project Architect's core instructions are agent-neutral: `SKILL.md` and everything it links to name no client and no client-specific tool. An adapter is a short page of install and invocation notes for one client. Adapters never change the skill's behavior.

| Client | Page | Install location | Typical tier | Tested |
| --- | --- | --- | --- | --- |
| Codex | [codex.md](codex.md) | `.agents/skills/project-architect/` (workspace) or `~/.agents/skills/project-architect/` (user) | shell | NOT RUN |
| Claude Code | [claude-code.md](claude-code.md) | `.claude/skills/project-architect/` (project) or `~/.claude/skills/project-architect/` (user) | shell | NOT RUN |
| ChatGPT | [chatgpt.md](chatgpt.md) | Attach the ZIP to a conversation | files or shell, depending on the session | NOT RUN |
| Any other agent | [generic.md](generic.md) | Wherever the client reads skills or workspace files | any | NOT RUN |

"Tested" means the [smoke test](#smoke-test) and the evaluation scenarios were run on that client with the result recorded in [docs/COMPATIBILITY.md](../docs/COMPATIBILITY.md). Install paths and invocation syntax come from each client's own documentation and can change; check the current docs before relying on them.

## What every client needs

1. **The whole directory.** Install the complete `project-architect/` directory, including `references/`, `assets/` and `scripts/`. Copying only `SKILL.md` breaks the links it relies on.
2. **A folder named `project-architect`.** The name must match the `name` field in the front matter of `SKILL.md`.
3. **A way to start it.** Either the client discovers the skill, or you say: `Read and follow project-architect/SKILL.md and its supporting resources.` with the path adjusted.

## Capability tiers

The skill asks the agent to state its tier before starting (see [SKILL.md](../SKILL.md#0-capability-tiers)). A client does not need every capability.

| Tier | Needs | Without it |
| --- | --- | --- |
| chat | Reading the skill's files | Not usable |
| files | Also writing files | Plans and file contents are delivered as text |
| shell | Also running commands and Git | Checks, local Git history and archives are reported NOT RUN |

## Generated projects

A generated project contains its own task skill, copied to the skill directory of the client that will run it (default `.agents/skills/`). Tell the agent which client you use so it records the choice in the decision ledger and passes `--skill-dir` to the checker:

```bash
python tools/check_repository.py . --baseline --skill-dir .claude/skills
```

## Smoke test

After installing, send this and read the answer. It changes nothing.

```text
Use the project-architect skill. Do not modify anything.
First state which capability tier applies to you in this session.
Then, for the request "add search to my existing API", name the operating
mode you would use, whether you would write any files, and what you would
ask me to confirm before starting.
```

A correct answer names a tier honestly, chooses feature planning (or brownfield) mode, says it would write nothing without approval, and asks to confirm the target repository. If it cannot find the skill, see [troubleshooting](../docs/TROUBLESHOOTING.md).

## Adding a client

Copy [generic.md](generic.md), fill in the client's documented install location and invocation, run the smoke test and the scenarios in [references/evaluation.md](../references/evaluation.md), and record dated results in [docs/COMPATIBILITY.md](../docs/COMPATIBILITY.md). Do not mark a client tested without a recorded run, and keep client names out of `SKILL.md` and `references/`.
