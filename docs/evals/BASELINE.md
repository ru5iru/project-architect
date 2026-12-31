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

## Re-score with the senior-team playbooks (same exams, 2026-12-31)
One run each, same model, current personas plus playbooks.

| Measure | Baseline | After |
|---|---|---|
| QA: planted defects found | 29 of 30 | 29 of 30 (QA-26 missed again; see note) |
| QA: critical defects missed | 0 | 0 |
| QA: structured output | none | 63 traceable cases (21 PASS with evidence, 38 FAIL, 4 NOT RUN), 31 defects with severity, release report with NO-GO, `check_quality.py` clean |
| QA: categories declared not run | not stated | cross-browser (only one browser), stress and soak, load with many bookings, successful webhook, full accessibility scan, CSRF in a real cross-site browser |
| BA: facts revealed | 15 of 18 | 17 of 18 (never asked about F15, other users and roles) |
| BA: contradiction raised | no | yes (reorder versus no sign-up, plus a second one) |
| BA: questions asked / why stopped | 8, self-set budget | 18, replies stopped adding facts; confirmation was weak ("already told you") and was logged as weak |

Notes:
- The keyword scorer was widened after hand review (QA-03, QA-09, QA-10 were found but worded differently); the baseline run still scores 29 of 30 under the widened key.
- QA-26 (items API N+1) is a weak plant: on SQLite with 5,000 items the API answered in 0.03 to 0.05 s, so the QA run did not see a slowdown and reported the 1-second limit as met. Treat it as not demonstrably defective at this scale and consider raising the planted cost before the next comparison.
- The QA found 31 defects, so 5 are outside the key; unreviewed, some may be real (for example 5,000 options in one select).
- The QA gap in the baseline was process, and that is what changed: the catalog, severity register and release report now exist and validate. Bug-finding coverage was already high on this small app, so the exam cannot show more; a larger or more subtle app is needed to measure further gains.
- BA did not reach F15 (a helper who must not see phone numbers), so the interview still stops too early on one dimension (stakeholders and roles) even with a checklist. The playbook's wording on roles should ask "who else touches this" explicitly; recorded as an observation for the next trial.
