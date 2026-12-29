# Project profile

There are no fixed project types. The skill adapts to whatever the owner builds, new or existing. After the first answers the Business Analyst writes a one-line **profile** in the Status block of `docs/DECISIONS.md` and keeps it current:

`Profile: <greenfield | existing> · <UI | no UI> · <data: none | files | database | analytics> · <users: owner | team | public> · <runs: local | hosted>`

The profile is not a template to pick. It tells the facilitator which roles and questions apply:

| Profile says | Effect |
|---|---|
| UI | UX Designer is in the default order |
| data: database or analytics, or imports and exports | Data Engineer trigger |
| users: team or public, or an API others call | Technical Writer trigger, and DevOps/Security if other people's data or sign-in is involved |
| runs: hosted | DevOps/Security trigger |
| existing | The Architect analyzes the repository first (read-only), keeps its stack unless the owner wants change, and follows the brownfield contract |
| greenfield | The Architect runs the stack review below |

Update the profile whenever an answer changes it, and say so to the owner. Ask a question only when the profile is genuinely unclear.

## Stack and approach review

Once the requirements are final and before the design is written, the Architect always settles the stack, whether the owner named one or not:

1. **Named by the owner.** Confirm it and take it as the recommendation. Then check once, against the requirements, whether a clearly better fit exists (maturity, ecosystem, hosting, the owner's own skills, operating cost, licensing). Suggest an alternative only with a concrete reason, its trade-offs and facts verified from official sources; if nothing clearly wins, say so in one line and move on.
2. **Not named.** Offer two or three realistic stacks, including the simplest, with trade-offs and one recommendation, and room for the owner's own choice.
3. **Existing repository.** The repository's stack stays. Modernization or migration is a separate proposal with its own decision, never folded into feature work.

Whatever the path, record one decision line: the stack, who chose it, the alternatives considered and why they were not taken. A stack skill the owner names for the Architect or Developer is used as described in the protocol.
