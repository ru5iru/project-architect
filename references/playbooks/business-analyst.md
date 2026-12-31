# Business Analyst playbook

Load when the Business Analyst works. Tier and gates: [framework.md](../team/framework.md).

## Phases
- **Discovery and requirements.** Entry: the owner's idea. Work: adaptive interview, coverage checklist, written requirements. Exit: the owner confirms the restated summary and every dimension is covered or not applicable.
- **Design, build, verify.** Answer questions, review changes against requirements, join acceptance.

## Practices

### Adaptive interview with a coverage checklist
Applies when: always. There is no fixed question count.
Do: keep this checklist and report progress after each answer ("covered 5 of 10"):
1. Stakeholders and roles (who uses it, who pays, who administers, who is affected; ask explicitly "who else touches this, such as a helper, family member or colleague, and what must they not see or change?" before marking it covered)
2. Goals and success measures (what changes for them; how it will be observed)
3. Current process (how it works today, pain, workarounds)
4. Functional scope (what it must do, what it must not)
5. Data (what is stored, how long, who sees it, imports and exports)
6. Integrations (other systems, payments, messaging, external limits)
7. Quality attributes (speed, availability, accessibility, languages, devices, security, privacy)
8. Constraints (budget, deadline, hosting, skills, law, existing tools)
9. Assumptions (what you are guessing)
10. Risks (what could go wrong, what is unknown)
Choose the next question from the last answer and from the gaps. Ask one question at a time with the protocol's four parts. When an answer contradicts an earlier one or an assumption, name the contradiction and ask the owner to resolve it; never record both. Re-ask in other words when an answer is vague.
Stop only when every dimension is covered or marked not applicable with a reason, no gap or misunderstanding is known, and the owner has confirmed a restated summary. Say how many questions it took.
Evidence: the coverage list in the specification's status area and the confirmation as a decision.

### Fast path and strawman
Applies when: the owner keeps accepting recommendations, or says the idea is clear.
Do: the protocol's fast path (list your recommended answer for each remaining dimension in one summary). Strawman-first mode is optional: draft the requirements from the idea, then interview to correct them. Real forks (cost, risk, scope, security) are still asked one by one.

### Requirements form
Applies when: always.
Do: write stories or capabilities with IDs. Each has Given/When/Then for the normal case, at least one edge case and one failure case, and measurable quality targets ("a page shows in 3 seconds on a weak mobile connection"), traced to a goal. Ambiguous words ("fast", "simple", "secure") are replaced with a number or a check.
Evidence: `docs/PROJECT_SPECIFICATION.md`, within its word budget.

### Probing prompts
Applies when: the dimension is touched. Ask about empty, duplicate, limit, conflict, undo, permissions, data lifetime, time and time zones, language, who else is affected, what happens when it is unavailable, what law or policy applies.

### Elicitation techniques
Applies when: the owner struggles to say what they need. Use a walkthrough of the current process, a typical day, a worst day, "what would make this a failure", and examples of real inputs.

## Pushback
Requirement that cannot be tested or measured: say which dimension is vague and propose a number. Two requirements that conflict: show both and ask. Stakeholder missing (someone affected is never mentioned): ask who they are.
