# Installation and updates

## Requirements

- An agent that can read the skill and its resources. Repository generation additionally requires local file creation and, for verification, command execution.
- Git for cloning and updating; Python 3.9+ for the optional standard-library validation tools.
- No separate package install or API key is required by the skill itself. Your agent may have its own requirements.

## Codex: user-wide installation

Clone the complete repository at `v1.0.0` for a fixed version. Run in a POSIX shell (macOS/Linux/Git Bash):

```bash
mkdir -p "$HOME/.agents/skills"
git clone --branch v1.0.0 https://github.com/ru5iru/project-architect.git "$HOME/.agents/skills/project-architect"
```

For a workspace-only installation, from the workspace root:

```bash
mkdir -p .agents/skills
git clone --branch v1.0.0 https://github.com/ru5iru/project-architect.git .agents/skills/project-architect
```

PowerShell user-wide equivalent:

```powershell
$target = Join-Path $HOME '.agents/skills/project-architect'
New-Item -ItemType Directory -Force (Split-Path $target) | Out-Null
git clone --branch v1.0.0 https://github.com/ru5iru/project-architect.git $target
```

The tag must be available on the remote for these commands to work. For a private repository, authenticate to GitHub using your normal credential manager or `gh auth login`. Do not put tokens in URLs or scripts. Clone only into a new directory. To install without a remote, extract a source archive and copy the entire `project-architect` directory into the corresponding skill directory, retaining LICENSE. Do not copy only `SKILL.md`.

Start or reload the agent session if required and invoke `$project-architect`. If the client does not discover the skill, explicitly ask it to read the installed `SKILL.md` and supporting files. See [OpenAI skill documentation](https://developers.openai.com/plugins/concepts/skills) and [Agent Skills specification](https://agentskills.io/specification). Client support can change.

## ChatGPT

Attach the full distribution ZIP to a conversation that can read files. Say: “Use the project-architect skill in the attached archive. My idea is ...”. This is a file-based workflow, not account-level installation. If your client provides native skill installation, use its documented flow. Do not assume that attaching a ZIP enables a permanent skill.

## Other agents

Use the agent's documented skill location, or give the agent the directory and explicitly request that it follow `SKILL.md`. Preserve relative paths. For Claude Code, consult [its skills guide](https://code.claude.com/docs/en/skills) for the supported user and project directories. Native behavior is not tested here.

## Update and remove

For a clone-based installation, first review `git status` and upstream changes. A tag-based installation has a detached HEAD: if clean, run `git fetch --tags origin`, review the desired version, and use `git switch --detach <reviewed-tag>` to update. If you deliberately track `master` instead, use `git pull --ff-only` only when clean and you want the latest approved changes. For ZIP installs replace the directory only after backing up personal modifications. Reload the agent if needed. To remove, move the skill directory out of the discovery path; keep any changes you want before deleting anything. This does not remove separately generated projects.

## Troubleshooting

- Not detected: verify the folder name is `project-architect`, the YAML header exists and the directory is in a supported skill location.
- Missing references: install the whole directory, including `assets` and `references`.
- Private clone denied: check the remote URL and authenticated account permissions.
- No terminal or file output: request the plan and file contents; do not expect a generated or verified archive.
- Python not found: use `python3` or `py -3` if appropriate; the planning instructions do not require Python at runtime.

## Using an existing codebase

Install/update the skill as above, then open the **target project** in the agent and invoke `$project-architect` with an adoption, feature, audit, modernization or replanning goal. Do not clone the skill over the project. Updating the planning skill does not change the generated project's own task skill or checker. See [existing project guide](EXISTING_PROJECT_GUIDE.md) for opt-in adoption and exact prompts.
