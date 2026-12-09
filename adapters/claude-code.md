# Claude Code

Status: documented, **NOT RUN** end to end. See [docs/COMPATIBILITY.md](../docs/COMPATIBILITY.md). The install locations and invocation below were checked against the [Claude Code skills guide](https://code.claude.com/docs/en/skills) and [`.claude` directory reference](https://code.claude.com/docs/en/claude-directory) on 2026-12-10; that confirms the documentation, not that the skill runs. Check them for changes.

## Install

For one project, from its root:

```bash
mkdir -p .claude/skills
git clone --branch v1.0.0 https://github.com/ru5iru/project-architect.git .claude/skills/project-architect
```

For all your projects:

```bash
mkdir -p "$HOME/.claude/skills"
git clone --branch v1.0.0 https://github.com/ru5iru/project-architect.git "$HOME/.claude/skills/project-architect"
```

The tag must exist on the remote. To install without a remote, copy the whole extracted directory to the same location.

## Invoke

Claude Code can load a skill when its description matches your request, or you can invoke it directly by name:

```text
Use the project-architect skill.
/project-architect
```

If the skill is not discovered, send `Read and follow .claude/skills/project-architect/SKILL.md and its supporting resources.`

## Capabilities

Claude Code normally has file and shell access, so the skill usually runs at the **shell** tier.

## Generated projects

Generated projects default to `.agents/skills/` for the task skill copy. If you will run the project in Claude Code, tell the agent so it places the copy in `.claude/skills/<project>-task/SKILL.md`, records the choice in `docs/DECISIONS.md`, and use:

```bash
python tools/check_repository.py . --baseline --skill-dir .claude/skills
```

Per its documentation, Claude Code reads `CLAUDE.md` and can [load an `AGENTS.md`](https://code.claude.com/docs/en/memory.md#agents-md) in place of one. Check that page for the current mechanism, then confirm with the smoke test that the agent follows the generated project's `AGENTS.md`.
