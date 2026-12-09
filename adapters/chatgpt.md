# ChatGPT

Status: documented, **NOT RUN** end to end. See [docs/COMPATIBILITY.md](../docs/COMPATIBILITY.md). Features differ by plan and change over time; check what your conversation can actually do.

## Install

There is no account-level installation. Attach a ZIP of the **complete** skill directory to a conversation that can read files. A ZIP of `SKILL.md` alone will not work. If your client offers native skill installation, use its documented flow instead, and do not assume that attaching a ZIP creates a permanent skill.

## Invoke

```text
Use the project-architect skill in the attached archive. Follow SKILL.md and
its supporting resources. My idea is: ...
```

Every prompt in the [prompt library](../docs/PROMPTS.md) works if you replace its first line with the line above.

## Capabilities

- **files** tier: the session can create files for you to download. The agent should deliver plans and generated files, and report command-based checks as NOT RUN.
- **shell** tier: the session can run code, so the agent can run the checkers and create archives. It should show real output.
- **chat** tier: the session cannot read the archive. Paste `SKILL.md` and the references you need, and expect plans and file contents as text.

The agent must state which applies instead of assuming.

## Generated projects

Ask for the project as a downloadable ZIP, then continue in a coding agent that works on files locally (see [Codex](codex.md), [Claude Code](claude-code.md) or [generic](generic.md)) to run the task skill. Tell the agent which client will run the project so the task skill copy lands in that client's skill directory.
