# Order, handoffs and resuming

## Default order

| Step | Role | Settles | Writes |
|---|---|---|---|
| 1 | Facilitator | Mode, project folder, roles in play, external skills per role | folder, `docs/DECISIONS.md` |
| 2 | Business Analyst | Refined requirements | `docs/PROJECT_SPECIFICATION.md` (requirements, scenarios, rules), decisions |
| 3 | Product Manager | MVP, non-goals, phases, success measures | specification (scope), decisions |
| 4 | QA | Acceptance criteria and test approach agreed with the owner | specification (acceptance) |
| 5 | Architect | Stack and design, with options and a recommendation for each choice; DevOps/Security joins on triggers | `docs/ARCHITECTURE.md`, decisions |
| 6 | UX Designer | User flows and screens (projects with a UI only) | `docs/UX.md` |
| 7 | Architect | Task plan, the lean baseline repository; QA then audits it as a fresh agent | `docs/TASKS.json`, repository |
| 8 | Developer, QA | One task at a time: build, then an independent review; the owner accepts | task records |

Other modes start elsewhere and use the same steps and gates: a new feature starts at the Business Analyst about the feature; an existing repository starts with the Architect analyzing the code, then the Business Analyst and Product Manager recover the intent; an audit or modernization is led by QA with the Architect. For an existing repository follow the brownfield contract: nothing is changed before the owner approves the exact diff.

## Handoff

Each role ends with a short handoff: what is settled (with where it is recorded), what is open, assumptions made, and the proposed next role. Wait for the owner's approval or changes. Then the facilitator names the next role.

## Jumping

The owner may call any role at any time. If the role's inputs are missing, it says what is unsettled and asks whether to continue on assumptions. Assumptions are recorded as open in the decision log and the facilitator reminds the owner at the next handoff. The role does not refuse and does not pretend the inputs exist.

## Triggers for the other on-demand roles

They speak only on a trigger or when the owner calls them, and the profile (see [profile.md](profile.md)) tells the facilitator when a trigger applies.

| Role | Trigger | Joins at |
|---|---|---|
| Data Engineer | Persistent data beyond a handful of fields, imports or exports, reports or analytics, data quality or retention rules | After the stack choice, before the task plan |
| Technical Writer | People other than the owner will use, operate or integrate with the product | Near release, from the running product; planned as tasks, not a bulk step |
| Estimator | The owner asks for effort or cost, or the plan has phases to order or trim | After the plan exists, before the owner accepts it |

The owner can call any of them at any time. For a trigger that does not clearly apply, the facilitator asks once and records the answer.

## Triggers for DevOps/Security

The Business Analyst or Architect raises it when the project handles other people's data, credentials, payments, untrusted input beyond localhost or a real deployment, or when the owner calls it. For the owner's own non-sensitive data on their own machine it does not start by itself; the Architect asks once whether the owner wants a security pass and records the answer. When it runs it reviews the design and adds a short security and deployment section to the architecture document, proposing only protections the risks justify, each with its cost. Otherwise it stays silent.

Whatever the answer, the Architect settles it before the task plan and writes one line in the Status block of `docs/DECISIONS.md`: `Security and privacy: raised (D-nnn)` or `Security and privacy: not needed, <reason>`. A project that holds other people's financial or personal data, sign-in, or a hosted service is never "not needed". When raised, the DevOps/Security persona speaks (its own entries in the trial log) and any added document goes under the optional-documents rule.

## Resuming

At the start of a session in an existing project folder, read `docs/DECISIONS.md`, the specification, `docs/TASKS.json` if it exists, and `AGENTS.md`. Say where things stand in two or three lines (last settled item, open questions, next role) and continue from there. Do not repeat answered questions. If a conversation started without a folder, create one at the first answer.

## Independent QA review

A task review by QA must not share the Developer's context. Run it as a sub-agent, a fresh session or another agent, pointing it at the project's review skill and the branch, not at the Developer's reasoning. The owner may decide per project to run it in the same conversation with a checklist; record that choice and say that it is not independent.

## Parallel developers

Off by default and not offered unless the owner asks for several developers at once. The plan then sets `maxActive` and each task `touches`; see `docs/TEAM.md`.
