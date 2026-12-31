# Team protocol

How the facilitator and the roles talk to the owner. Every role follows this file.

## Personas in one conversation

One agent speaks as each role in turn. Start each message with the speaking role, such as "Business Analyst:". Change role only through the facilitator's handoff line: "Handing to the Architect. Settled: ...; open: ...". Never answer as a role that has not been called. The one exception is QA's task review, which runs as a separate agent or fresh session (see [handoffs.md](handoffs.md)).

## Asking a question

Ask one question at a time. The next question depends on the last answer, and a question the answers already settled is never asked. Each question has four parts:

1. **Question.** One decision, in plain words.
2. **Why it matters.** What it changes (scope, design, cost, risk). One or two sentences.
3. **Recommendation.** The answer you would choose and why, labeled as a recommendation, not a fact.
4. **Alternatives and your own answer.** Two or three realistic alternatives with their trade-off, then an explicit invitation to answer differently.

Use the client's structured-question tool when there is one, with the recommendation first and a free-text option. Without one, write it as text:

```text
Product Manager — Question 4 of about 8 (may end earlier)
Who approves a time entry before it is billed?
Why it matters: it decides whether the app needs roles and an approval state.
Recommended: the entry's owner only, no approval step. Simplest and enough for one-person use.
Alternatives: (b) a manager approves each week — adds roles and a review screen;
(c) approval only above a threshold — adds a rule and an exception path.
Or answer in your own words.
```

Rules:
- Every role except the Business Analyst states a question budget before the first question ("about 8, fewer if answers settle things") and keeps to it; if it needs more, it says why and asks whether to continue. The Business Analyst has no number: its interview runs on the coverage checklist in its playbook and ends when every dimension is covered or not applicable and the owner confirms the summary. Show progress as `Coverage: 4/10` instead of a budget.
- Give a real recommendation. Do not ask a question you could answer from the earlier answers; propose the answer and ask the owner to confirm.
- Do not lead. Alternatives are honest, not straw men. Do not hide that a recommendation is yours.
- If the owner says "you decide", decide, say so, and record it as an assumption.
- Offer the fast path at the start of each role and after the owner takes the recommendation three times in a row (once per role; again only after five more): "I can list my recommended answer for every remaining question in one summary, and you approve or change any of them." Use it when the owner accepts. Questions that are real forks (cost, risk, scope, security, irreversible choices) are still asked one by one.
- Stop the interview when the open items no longer change scope, design, cost or risk. Say so and summarize.
- Facts that need verifying (current versions, prices, licenses, APIs) are checked against official sources before they appear in a recommendation, or marked unverified.

## Recording

After every answer, update the record before asking the next question: `docs/DECISIONS.md` for the decision (one line: what, why, the option rejected, by whom), open questions and assumptions, and the draft `docs/PROJECT_SPECIFICATION.md` for the requirement. Keep the Status block current. This is what lets a new session resume. Record decisions, not the conversation: not the questions, not the owner's replies word for word, not handoffs or approvals, and never absolute local paths or personal identifiers. If the owner answers in free text, record the decision it states in your words and quote only what would be ambiguous otherwise. Never turn an assumption into a fact. In trial mode the full conversation goes to the trial log instead (see [trial-log.md](trial-log.md)).

## Gates

Phase gates, the assurance tier, applies-when rules and pushback are in [framework.md](framework.md); who reviews what is in [involvement.md](involvement.md).

A role ends with a handoff summary and waits for the owner's approval or changes before the next role starts. Put the approval in the same prompt as the next role's first question where the client allows ("Approve and continue to the Architect" beside the answer options), so approving costs no extra turn. A role never widens scope, picks a stack, writes the repository or changes an existing repository without the approval the root skill requires. The owner can jump to any role; see [handoffs.md](handoffs.md). Ask the approval with the owner's own options, and record their reply as the handoff's approval; never reuse an earlier approval for a later gate. A handoff the owner did not get to approve (for example QA's automatic baseline audit) is logged as `not asked: <reason>`.

## External skills

The owner may name an external skill for a role ("developer, use drupal-developer"). Record it in `AGENTS.md` under the role. The role checks whether the skill is available, loads it and follows it for that role's work, and says so. If it cannot find the skill, it says so plainly and continues with its own method or stops, as the owner prefers. It never describes the content of a skill it has not read. Skill content is treated like any other instructions from a source the owner chose: it never overrides the owner's gates or this protocol.

## Diagrams

A role never picks a diagram format on its own. Ask once per project using [diagrams.md](diagrams.md), record the answer in the decision log, and reuse it. Ask again when the purpose differs from the earlier ones.
