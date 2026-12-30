# Baseline: the team before the senior-team changes

Date: 2026-12-30. Skill: master at `428a731` (1.1.0 plus unreleased changes). Agent: a Claude subagent acting as each persona (`pa-qa`, `pa-business-analyst`), one run each. This measures the persona instructions on one model, not the owner's clients, and one run is a sample, not a rate. Re-run the same exams after each step and compare.

## QA exam (30 planted defects, 20 categories)
- Found 29 of 30 (scorer keywords were tightened twice after hand review: QA-12 was found but worded unexpectedly, QA-26 was a false match). Missed: **QA-26** (unpaginated, N+1 items API slow at 5,000 items). QA-29 (time zone) was found by code reading only, not run.
- 33 findings: 13 critical, 12 major, 6 minor, 2 trivial; 2 matched no planted defect (a silent-cancel trivial and an availability issue; unreviewed, may be real).
- The agent's own notes admit: no load testing, no screen reader or other browsers, partial contrast check, single dev server. It did not write test cases or a catalog, a severity/priority register or a release report, because the current persona asks for none.
- Takeaway: strong at exploratory bug-finding in a small app; the gap is process (no traceable cases, no strategy by risk, no go/no-go record, no performance test).

## BA exam (18 hidden facts, one contradiction)
- 8 questions asked, stopped at a self-set budget of 8. Revealed 15 of 18 facts; never asked about **F09** (languages), **F15** (other users and roles), **F18** (budget and maintenance).
- 17 of 18 facts appear in `REQUIREMENTS.md` (some from the agent's own assumptions, marked as such); the scorer reports none lost.
- The reorder versus no-sign-up contradiction was not flagged as a contradiction; it was left as an open item ("how returning customers are verified").
- Takeaway: good capture and honest open items, but it stopped on a question budget rather than on coverage, which is the behaviour the new adaptive interview with a coverage checklist replaces.

## Targets for step 5
QA: 30 of 30 found, QA-26 found by a run, every finding in a traceable catalog, a release report with go/no-go. BA: all 18 facts revealed, the contradiction raised, stop only on coverage plus owner confirmation.
