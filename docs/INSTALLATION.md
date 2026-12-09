# Installation and updates

## Requirements

- An agent that can read the skill's files. Generating a repository also needs file-writing tools, and verification, Git history and archives need command execution. See the [capability tiers](../adapters/README.md#capability-tiers).
- Git for cloning and updating, and Python 3.11 or newer for the optional standard-library checkers.
- No package install or API key is required by the skill itself. Your agent may have its own requirements.

## Install

Installation is the same idea for every client: put the **complete** `project-architect/` directory where the client reads skills, then start a new session.

| Client | Guide |
| --- | --- |
| Codex | [adapters/codex.md](../adapters/codex.md) |
| Claude Code | [adapters/claude-code.md](../adapters/claude-code.md) |
| ChatGPT | [adapters/chatgpt.md](../adapters/chatgpt.md) |
| Any other agent | [adapters/generic.md](../adapters/generic.md) |

Rules that apply everywhere:

- Never copy only `SKILL.md`; it links to `references/`, `assets/` and `scripts/`.
- The folder must be named `project-architect`, matching the `name` in `SKILL.md`.
- Clone into a new directory, never over an existing project.
- For a private repository, authenticate with your normal credential manager or `gh auth login`. Do not put tokens in URLs or scripts.
- Without a remote, extract a source archive and copy the whole directory, keeping `LICENSE`.
- If the client does not discover the skill, ask it to read the installed `SKILL.md` and its resources. See the [Agent Skills specification](https://agentskills.io/specification) for the format; client support can change, and no client is tested yet ([compatibility](COMPATIBILITY.md)).

Then run the [smoke test](../adapters/README.md#smoke-test).

## Update and remove

For a clone-based installation, check `git status` and the upstream changes first. A tag-based install has a detached HEAD: if the tree is clean, run `git fetch --tags origin`, review the version you want, and `git switch --detach <reviewed-tag>`. If you deliberately track `master`, use `git pull --ff-only` only when clean. For ZIP installs, back up personal changes, then replace the directory. Reload the agent if needed.

To remove, move the directory out of the client's discovery path and keep any changes you want before deleting anything. This does not affect projects the skill generated.

Updating the skill does not change a generated project's own task skill or checker. See [Updating an older generated project](EXISTING_PROJECT_GUIDE.md#updating-an-older-generated-project).

## Using it on an existing codebase

Install the skill as above, then open the **target project** in the agent and state an adoption, feature, audit, modernization or replanning goal. Do not clone the skill over the project. See the [existing project guide](EXISTING_PROJECT_GUIDE.md).

## Problems

See [troubleshooting](TROUBLESHOOTING.md).
