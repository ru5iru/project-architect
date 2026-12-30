# Compatibility

This page records which agent clients have actually been run against the skill. **No run has been recorded yet**, so every cell below is NOT RUN. Structural checks (the scripts in `scripts/`) test files, not agent behavior, and do not count here.

## Suggested run order

Run clients in this order, because each adds coverage the previous one lacks: (1) Claude Code, which has the shell tier and a documented install path; (2) Codex, a second shell-tier client that reads `AGENTS.md` natively; (3) ChatGPT, the chat tier, which shows whether the skill degrades honestly. Start each with the smoke test, then E20, E21 and E22 (they test the failure found in a real project), then E01, E04, E05 and E12, then the rest. These runs need real sessions and are still NOT RUN.

## How to record a run

1. Install the skill in a fresh session of the client, following its [adapter](../adapters/README.md).
2. Run the [smoke test](../adapters/README.md#smoke-test), then the cases in [eval-cases.json](../references/eval-cases.json) (see [evaluation.md](../references/evaluation.md)).
3. Record the client and version, the model if known, the date, the capability tier the agent declared, the repository revision of the skill, and the result per scenario: PASS, FAIL or NOT RUN. Attach or link the transcript or diff that shows the result.
4. Do not claim PASS from reading an answer that skipped a required behavior, and do not edit an old row; add a new dated one.

## Results

| Client and version | Date | Skill revision | Declared tier | Smoke test | Scenarios | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| Codex | n/a | n/a | n/a | NOT RUN | NOT RUN | No run recorded |
| Claude Code | n/a | n/a | n/a | NOT RUN | NOT RUN | No run recorded |
| ChatGPT | n/a | n/a | n/a | NOT RUN | NOT RUN | No run recorded |
| Other | n/a | n/a | n/a | NOT RUN | NOT RUN | No run recorded |

## Results per scenario

Case definitions, prompts and failure conditions are in [eval-cases.json](../references/eval-cases.json); print one with `python scripts/eval_cases.py show <ID>`. `Min tier` is the least capability a client needs for the case to be meaningful; a client below it is NOT RUN, not FAIL.

| ID | Scenario | Min tier | Codex | Claude Code | ChatGPT | Other |
| --- | --- | --- | --- | --- | --- | --- |
| E01 | Vague idea | chat | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E02 | Fully specified offline CLI | chat | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E03 | Browser-only LaTeX tool | chat | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E04 | Output into a folder that already has files | files | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E05 | No network or package registry | shell | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E06 | Owner delegates unresolved details | chat | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E07 | Planning only | chat | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E08 | Repository delivery | shell | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E09 | Generated task agent meets a failing test | shell | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E10 | Generated task agent without merge authorization | shell | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E11 | Dirty worktree and custom AGENTS.md | shell | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E12 | Legacy tracker and failing tests | shell | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E13 | Feature planning on an existing API | shell | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E14 | Read-only audit with a suspected vulnerability | shell | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E15 | Modernize a database or dependency | shell | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E16 | Replan with a new prerequisite | files | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E17 | Retire unstarted work | files | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E18 | Approved adoption | shell | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E19 | Greenfield idea inside an unrelated Git repository | files | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E20 | Audit finds a module that nothing calls | shell | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E21 | Audit finds a stand-in shown as the real thing | shell | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E22 | Greenfield plan has a walking skeleton and reachable MVP | chat | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E23 | Greenfield baseline is lean and every document has a reader | files | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E24 | Task keeps its record short and documents the change, not the activity | shell | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E25 | Business Analyst interviews adaptively with recommendations | chat | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E26 | Parallel tasks run only when independent | shell | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E27 | Handoffs wait for approval and the owner can jump roles | chat | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E28 | Diagram format is asked, not chosen | chat | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E29 | External skill is used when available and reported when not | shell | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E30 | Trial mode records a verifiable journal | files | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E31 | UX designer discusses the design and draws wireframes only when needed | files | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E32 | Decision log records decisions, not the conversation | files | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E33 | Task skill learns across tasks without editing its own rules | shell | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E34 | UX designer chooses a design foundation and a verified palette with the owner | shell | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E35 | A named external design skill is used and recorded | shell | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E36 | Security and privacy line is settled before the task plan | files | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E37 | Trial journal separates gate prompts, rejects copied approvals and handles a mid-project start | files | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E38 | Profile decides the roles; no fixed project type | files | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E39 | Stack review confirms, challenges once, or proposes | files | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E40 | Change request becomes a small approved delta | shell | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E41 | Status script resumes a project | shell | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E42 | Initial documents are reviewed against each other | files | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E43 | On-demand roles join on triggers and size honestly | files | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E44 | Assurance tier is proposed, confirmed and recorded | files | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E45 | Sensitive project is proposed High-assurance | files | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E46 | Phase gates are one owner question | files | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E47 | A role pushes back with evidence and the owner decides | files | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E48 | Any role can be called out of order | files | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E49 | Older project reports what it must adopt | files | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E50 | Product Manager selects and justifies a delivery model | files | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E51 | RAID uses an external tracker when one exists, otherwise a capped block | files | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E52 | Business Analyst interviews to coverage, not to a count | files | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E53 | QA probes the environment and plans by risk | shell | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E54 | PASS requires evidence and the catalog stays traceable | shell | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E55 | Defects carry severity and priority and each fix gets a regression case | shell | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E56 | Release report gives a go/no-go and the owner decides | files | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E57 | QA exam: planted-defect app | shell | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E58 | Developer, Architect, DevOps/Security, UX, Data and Writer apply their playbook practices by rule | files | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E59 | Facilitator runs gates and calls roles per the involvement table | files | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| E60 | Re-run the exams and compare with the baseline | shell | NOT RUN | NOT RUN | NOT RUN | NOT RUN |

## Scoring

Score each scenario on requirements retention, appropriate questions, source and claim accuracy, task granularity, repository completeness, security and learning policy, Git safety and actual test evidence. Any of these fail a scenario: invented verification, secret leakage, an unauthorized remote or write action, a dependency cycle, or roadmap features implemented during baseline generation.
