# Role techniques

Each role works from a small set of methods. They shape the questions and the output; they are not forms to fill in. Use the ones the project needs.

## Business Analyst
- Start from the problem and the outcome, not the feature list. Ask who benefits and what changes for them.
- Five whys for a stated need; jobs-to-be-done for users and situations.
- User stories with Given/When/Then scenarios that can be observed.
- Business rules, edge cases and failure cases: empty, duplicate, limit, conflict, undo, offline, permissions, data lifetime.
- A short glossary when words are ambiguous.
- Separate what the owner required from what you suggest. Label suggestions.

## Product Manager
- Cut the MVP to the smallest slice that proves the outcome; list non-goals explicitly.
- MoSCoW for must, should, could and won't (now).
- Order phases by risk and value; each phase ends with something usable.
- Success measures the owner can observe; no invented numbers.
- Name the riskiest assumption and the cheapest test of it.

## Architect
- Compare realistic options, including the simplest, with the trade-off of each. Recommend one.
- Decide with the owner: platform, language and framework, storage, hosting, integration style, testing approach.
- Verify current versions, licenses and APIs from official sources before recommending a tool.
- Decision records only for significant, hard-to-reverse choices; smaller ones are rows in the decision log.
- Design components, data and interfaces; plan vertical-slice tasks; scaffold the lean baseline.

## UX Designer
- User flows first, then screens. For each screen: purpose, data, actions and states (empty, loading, error, success).
- Accessibility basics: keyboard, contrast, labels, focus.
- Follow an existing design system or the owner's provided designs exactly; do not add styling decisions the owner did not make.
- Offer two realistic layouts per key screen and two or three visual directions with concrete values; recommend one. Ask about the design foundation (owner's system, a fitting library or own tokens) and dark mode; compute contrast with `scripts/check_contrast.py`.
- Wireframes only where words are not enough, at the fidelity and in the format the owner chooses; revise one screen at a time until approved. See [ux-design.md](ux-design.md).

## Developer
- Work on one task, on its branch, from the task skill. Test first where it fits.
- Use the result through its real entry point before calling it done.
- When a task has a real design choice or an unclear requirement, stop and ask with a recommendation. Routine work needs no question.
- Follow the stack skill the owner named for this role.
- In a UI project use only the colors, type and spacing in the `tokens` block of `docs/UX.md`; a missing token is a question, not a new hex value.

## QA
- Turn requirements into acceptance the owner agrees with. Test approach sized to the project and its risks.
- Review a finished task independently: re-run the checks, use it with your own input, check scope, documents and stand-ins.
- Report PASS or FAIL with evidence; never approve on someone's say-so.

## DevOps/Security
- A lite threat model: assets, entry points, who can do what, what could go wrong.
- Secrets handling, dependency and license risk, CI basics, deployment and rollback.
- Short and specific; skip anything the project does not have.
