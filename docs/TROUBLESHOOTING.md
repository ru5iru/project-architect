# Troubleshooting

Find the symptom, then the fix. If nothing matches, run the [smoke test](../adapters/README.md#smoke-test) and check which capability tier the agent declared.

## Installation and discovery

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| The agent does not know the skill | The client did not discover it, or the session started before install | Reload the session. Verify the folder is named `project-architect` and sits in the client's skill location (see [adapters](../adapters/README.md)). Otherwise say: `Read and follow project-architect/SKILL.md and its supporting resources.` |
| The skill runs but links or references are missing | Only `SKILL.md` was copied | Install the whole directory, including `references/`, `assets/` and `scripts/` |
| The agent only sees part of the references | Partial upload or a size limit | Re-attach the complete ZIP, or paste the references the current step needs |
| `git clone` is denied | Wrong remote URL or no access | Check the URL and your account; authenticate with your credential manager or `gh auth login`. Do not put tokens in URLs |
| `git clone --branch v1.1.0` fails | The tag is not on the remote | List tags with `git ls-remote --tags <url>` or clone the default branch and check out a reviewed commit |

## Behavior in a session

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| No files were created | The session has the chat tier, or no file tools | Ask the agent which tier applies. Request the plan and file contents as text, or use a client with file access |
| Checks say NOT RUN | The session cannot run commands, or Python is missing | Expected and honest. Run the commands yourself, or use `python3` or `py -3` if `python` is not found |
| The agent keeps asking questions you already answered | The decision ledger was lost, for example in a new conversation | Paste the latest decision ledger and plan and say to resume from it |
| The agent started changing your existing repository | The request read as a task, not as planning | Stop it. Existing repositories are read-only until you approve an exact diff; restate the goal as adoption, audit or planning, and point it at the target path |
| A fresh idea turned into adoption of the current repository | The working directory was an unrelated Git repository | Name the new directory and say it is a greenfield project |
| The agent says it cannot find a script | A script path was read relative to the project instead of the skill | Paths in `SKILL.md` are relative to the skill's directory; point the agent at it |

## Checker messages

These come from `scripts/check_repository.py` on a generated project.

| Message | Meaning | Fix |
| --- | --- | --- |
| `Missing or empty <file>` | A required document does not exist or has no content | Create it from the matching file in `assets/templates/` |
| `Unresolved template token in <file>` | A `{{PLACEHOLDER}}` is still in a live document | Replace it with the project's real content |
| `Invalid task skill manifest` | The root `SKILL.md` front matter is not valid | It needs `name` and `description` between `---` lines; the name must be lowercase with hyphens |
| `Discoverable task skill is missing or differs from root skill (<path>)` | The skill copy is absent, in another directory, or not byte-identical | Copy the root `SKILL.md` to the path shown, or pass `--skill-dir <dir>` if the project keeps the copy elsewhere |
| `--skill-dir must be a relative path inside the repository` | The option was absolute or used `..` | Use a relative path such as `.claude/skills` |
| `Cannot load plan: ...` | `docs/TASKS.json` is missing or is not valid JSON | Fix the file; every task needs the fields in `TASKS.example.json` |
| `<ID> missing from roadmap` | An older project keeps an optional `docs/IMPLEMENTATION_ROADMAP.md` that lacks a task | Add the task to it, or delete the roadmap and let the JSON be the plan |
| `HINT: ... re-run with --brownfield` | The plan was replanned (IDs out of order, requirements retired or tasks superseded) and was checked in the default mode | Run the checker with `--brownfield`; it keeps history intact |
| `WARN: ...` | Advisory only: a core document lacks an `Update when:` line, a record is long, or many tasks are docs tasks | Add the line, shorten the record, or fold the docs work into the tasks that cause it. Warnings never fail the check |
| `Missing record <ID>` | A task is `IN_PROGRESS`, `BLOCKED` or `DONE` without `docs/evidence/<ID>.md` | Create the record from `docs/templates/TASK_RECORD.md` |

A passing checker proves structure only. It does not prove the design is sound, tests pass, CI ran or the owner approved anything.

## Checking the skill itself

These come from `scripts/check_skill.py`, which maintainers run on this repository.

| Message | Fix |
| --- | --- |
| `Missing/empty: <file>` | Restore the file, or remove it from `REQUIRED` if it was removed on purpose |
| `SKILL.md: ...` | Fix the front matter: `name` is 1 to 64 lowercase letters, digits and single hyphens and must be `project-architect`; `description` is at most 1024 characters |
| `No template for required generated file: ...` | Add the named template under `assets/templates/` |
| `missing link ...` | Fix or remove the broken relative link |

## Still stuck

Open an issue using the bug report template and include the client and version, the declared tier, the prompt you sent and what the agent did. Do not paste secrets or private repository contents. For security problems follow [SECURITY.md](../SECURITY.md).
