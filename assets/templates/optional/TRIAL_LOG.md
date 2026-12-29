# Trial log

Purpose: a full, verifiable record of one working session with the skill, kept while the skill is being tested so its behavior can be checked and the skill improved. It is not project documentation.
Update when: after every turn of the session; never edited afterwards except to redact a secret. Delete the folder when the trial is over.

This folder holds `README.md` (this file) and `session.md` (the journal). Everything the owner or the agent said that matters goes in `session.md`, in order, before the next question is asked.

## Entry format

Each entry starts with a header line, then `Key: value` lines. A long value continues on following lines indented by two spaces.

```text
## T007 | 2026-12-28 15:02 +05:30 | Business Analyst | question
Question: <the question exactly as shown to the owner>
Why: <why it matters, as shown>
Recommended: <the recommendation, as shown>
Alternatives: <the alternatives, as shown>
Budget: 3/8
```

`T<number>` counts up from T001. The time is the real local time from a clock tool, or `n/a`. Never invent a time. The role is the persona speaking, or `Facilitator`.

## Kinds and keys

| Kind | Keys |
|---|---|
| session | Skill (name, version, commit if known), Client, Model if known, Mode, Tier, Roles, External skills, Trial mode, Started (`mid-project` only if the journal begins after earlier work) |
| question | Question, Why, Recommended, Alternatives, Budget (`n/total`); or `Gate` (`handoff`, `review`, `summary` or `fast-path`) instead of Budget for a review or handoff prompt, which does not count against the role's question budget |
| answer | Owner (the owner's words, verbatim), Choice (`recommended`, `alternative`, `own`, `approve`, `fast-path`), Recorded (decision ids and files updated) |
| handoff | From, To, Settled, Open, Approval (the owner's words for this handoff, verbatim; if the owner was not asked, write `not asked: <reason>`, never copy an earlier approval) |
| decision | Decision, Why, By (the agent decided under delegation, say so), Recorded |
| research | Source, Finding, Verified (starts with `yes`, `no`, `partial` or `unverified`; a short note may follow) |
| action | Did (file written, command run, skill loaded), Result |
| check | Command, Result (`PASS`, `FAIL`, `NOT RUN`), Output (short, relevant part) |
| deviation | Rule (the skill rule not followed or unclear), What, Why |
| observation | Note (friction, ambiguity, missing guidance, a suggested change to the skill) |
| error | What, Fix |

## Rules

- Log what happened, including mistakes, corrections and anything the owner changed their mind about.
- Quote the owner verbatim in `Owner:` and `Approval:`. Log the question as shown, not a summary.
- Record a `deviation` whenever a skill rule was not followed or could not be followed, and an `observation` whenever the skill was unclear, got in the way or was missing something. These are the most valuable entries.
- Do not log secrets, tokens, credentials or private data beyond what the owner typed for the project. Redact with `[redacted]`.
- Do not log absolute local paths; use relative paths.
- Started mid-project (a skill update arrived while work was under way)? Put the earlier documents, trimmed of secrets and absolute paths, in `trial-log/legacy/`, add `Started: mid-project` to the session entry and log a `deviation` that says what is missing. Never rebuild earlier turns from memory.
- The journal is append-only. Keep entries short; do not narrate.
