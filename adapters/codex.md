# Codex

Status: documented, **NOT RUN** end to end. See [docs/COMPATIBILITY.md](../docs/COMPATIBILITY.md). Locations and syntax follow the [OpenAI skills documentation](https://developers.openai.com/plugins/concepts/skills) and the [Agent Skills specification](https://agentskills.io/specification); check them for changes.

## Install

User-wide, in a POSIX shell (macOS, Linux, Git Bash), pinned to a release tag:

```bash
mkdir -p "$HOME/.agents/skills"
git clone --branch v1.1.0 https://github.com/ru5iru/project-architect.git "$HOME/.agents/skills/project-architect"
```

For one workspace, from its root:

```bash
mkdir -p .agents/skills
git clone --branch v1.1.0 https://github.com/ru5iru/project-architect.git .agents/skills/project-architect
```

PowerShell, user-wide:

```powershell
$target = Join-Path $HOME '.agents/skills/project-architect'
New-Item -ItemType Directory -Force (Split-Path $target) | Out-Null
git clone --branch v1.1.0 https://github.com/ru5iru/project-architect.git $target
```

The tag must exist on the remote. Authenticate with your normal credential manager or `gh auth login`; never put tokens in URLs. To install without a remote, copy the whole extracted directory into the same location, keeping `LICENSE`.

## Invoke

Start or reload a session, then use either form:

```text
$project-architect
Use the project-architect skill.
```

If the skill is not discovered, send `Read and follow .agents/skills/project-architect/SKILL.md and its supporting resources.`

## Capabilities

Codex agents normally have file and shell access, so the skill usually runs at the **shell** tier. If your session is sandboxed without command execution, the agent should say so and report checks as NOT RUN.

## Generated projects

The default skill directory `.agents/skills/` is Codex's, so the checker needs no extra option.
