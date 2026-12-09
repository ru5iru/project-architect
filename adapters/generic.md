# Any other agent

Status: documented, **NOT RUN** on any specific client. Use this page for a client without its own adapter, and as the template for a new one.

## Install

1. Find your client's documented location for skills, rules, project instructions or readable workspace files.
2. Copy the complete `project-architect/` directory there, keeping relative paths and `LICENSE`.
3. If the client has no skill discovery, keep the directory in the workspace and start each session by telling the agent where it is.

## Invoke

```text
Read and follow project-architect/SKILL.md and its supporting resources.
```

Adjust the path. Then continue with any prompt from the [prompt library](../docs/PROMPTS.md), replacing its first line with this one.

## Pointer file, only if your client needs one

Some clients read a fixed instruction file instead of discovering skills. If yours does, add a single line to that file, keeping the skill itself unchanged:

```text
For project planning, follow project-architect/SKILL.md and its supporting resources.
```

Do not paste the skill's contents into the instruction file; a copy drifts from the original.

## Capabilities

State which tier the session has (see [capability tiers](README.md#capability-tiers)). If the client cannot write files or run commands, ask for plans and file contents as text.

## Generated projects

Tell the agent which skill directory your client reads. It records the choice in the decision ledger and the checker verifies the copy:

```bash
python tools/check_repository.py . --baseline --skill-dir <your-client-skill-dir>
```

## Before you call it supported

Run the [smoke test](README.md#smoke-test) and the scenarios in [references/evaluation.md](../references/evaluation.md), then record dated results in [docs/COMPATIBILITY.md](../docs/COMPATIBILITY.md). Until then the client is NOT RUN.
