# Claude Code

Status: documented, **NOT RUN** end to end. See [docs/COMPATIBILITY.md](../docs/COMPATIBILITY.md). Locations and syntax follow the [Claude Code skills guide](https://code.claude.com/docs/en/skills); check it for changes.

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

Start a session, then ask in natural language or name the skill. Use whichever your version supports:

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

Claude Code reads its own instruction file (`CLAUDE.md`) rather than `AGENTS.md` by default. Check the guide above for how to point it at the generated `AGENTS.md`, for example by importing it from `CLAUDE.md`, and confirm in the smoke test that the agent follows the project's rules.
