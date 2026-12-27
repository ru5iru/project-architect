# Working as a team

Project Architect can run as one agent wearing each role in turn, or as a team in which separate agents each take a role. The work and the gates are the same either way. The team form helps when your client can start sub-agents or you run several sessions: roles get fresh context, a reviewer is independent of the builder, and independent tasks can run side by side.

Nothing here has been run on a real client yet; see [COMPATIBILITY.md](COMPATIBILITY.md).

## Two teams

**Planning team** (this repository, `skills/`): turns an idea or an existing repository into a verified plan and baseline.

| Role | Skill | Reads | Writes |
|---|---|---|---|
| Lead | `project-architect` (root) | everything | decision ledger, owner conversation; delegates and gates |
| Discovery analyst | [pa-discovery](../skills/pa-discovery/SKILL.md) | idea or repo | findings brief, rows in `docs/DECISIONS.md` |
| Designer | [pa-designer](../skills/pa-designer/SKILL.md) | decisions | `docs/PROJECT_SPECIFICATION.md`, `docs/ARCHITECTURE.md` |
| Planner | [pa-planner](../skills/pa-planner/SKILL.md) | spec, architecture | `docs/TASKS.json` |
| Scaffolder | [pa-scaffolder](../skills/pa-scaffolder/SKILL.md) | all of the above | the baseline repository, starter verification |
| Auditor | [pa-auditor](../skills/pa-auditor/SKILL.md) | the produced files only | findings, no edits |

**Delivery team** (generated into a project when you opt in, from `assets/templates/team/`): builds the plan.

| Role | Skill | Does |
|---|---|---|
| Lead | `<project>-lead` | picks eligible tasks, assigns builders, sends candidates to review, updates status |
| Builder | `<project>-task` | implements one task on its own branch and writes its record |
| Reviewer | `<project>-review` | re-runs the evidence on the candidate branch as a different agent, reports PASS or FAIL |

## Handoffs are files, not memory

Agents do not share a conversation, so each role leaves its result where the next one reads it, and creates no extra documents for the purpose.

1. Discovery and every other role put decisions, open questions and assumptions in `docs/DECISIONS.md`. The lead alone talks to the owner and records the answers there.
2. The designer's output is the specification and architecture. The planner's is `docs/TASKS.json`. The scaffolder's is the repository and `docs/evidence/STARTER_VERIFICATION.md`.
3. In delivery, a task's status lives in `docs/TASKS.json` and its evidence in `docs/evidence/<ID>.md`. A reviewer appends a short `## Review` section to that record.

A role that cannot continue returns a question or a blocker to the lead and stops.

## Gates stay with the owner

Roles may not widen scope, merge, push, publish or change an existing repository without the approval the root skill already requires. The auditor and reviewer exist to catch what the author missed, not to approve on the owner's behalf. Passing review is local acceptance; integration is still the owner's.

## Running tasks in parallel

The default is one task at a time. Parallel work is opt-in, per plan:

- The plan sets `maxActive` (1 to 8) and every task that may run in parallel lists `touches`, the paths or globs it may change.
- Only tasks whose prerequisites are done and accepted, and whose `touches` do not overlap, run together. Tasks that share a file or an unsettled contract run one after the other. The first walking skeleton stays sequential.
- Each builder works on its own branch in its own worktree or clone. While tasks run in parallel only the lead edits task status, on the integration branch, so builders do not conflict on `docs/TASKS.json`.
- `check_repository.py` rejects more active tasks than `maxActive`, or active tasks without disjoint `touches`. It cannot check that a builder stayed inside its `touches`; the reviewer does.

## Using it with your client

- **A client with sub-agents:** start the lead (root skill) and ask it to run the planning team. It starts one sub-agent per role with the role's `SKILL.md` as its instructions, and passes only the files the role reads.
- **Separate sessions:** open each role in its own session, point it at its `skills/<role>/SKILL.md`, and carry the files between them. Use a clean session for the auditor.
- **One agent:** ignore the roles and follow the root skill's steps. They are the same work.

Role skills link to the shared `references/` with relative paths, so they work when this repository is installed as one skill folder. Installing a role on its own means copying `references/`, `assets/` and `scripts/` with it. That layout is untested.

## Try it and share the output

To test the lean documentation and the team on a project of your choice:

1. Run the planning team (or the single-agent flow) on an idea, up to the pre-development baseline. Do not implement tasks.
2. Run `python tools/check_repository.py . --baseline` in the generated repository and keep any `WARN:` lines.
3. Share the generated repository (or its `README.md`, `docs/` and `AGENTS.md`), the file count, which roles ran in which sessions, and where you had to correct the agents.

What to look for: files nobody would open, sections that repeat another file, documents without an `Update when:` line, tasks that only write documents, and handoffs that lost information.
