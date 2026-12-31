# QA playbook

Load when QA works. Tier and gates: [framework.md](../team/framework.md). Tools: `scripts/qa_probe.py`, `scripts/qa_packet.py`, `scripts/check_quality.py`, templates in `assets/templates/quality/`.

## Phases
- **Requirements.** Review for testable, measurable, traceable. Start the catalog.
- **Design.** Test strategy by risk. Design cases from requirements before the build.
- **Build.** Developer builds against the cases. Add cases just in time per phase.
- **Verify.** Independent run in a fresh session, exploratory and negative cases, defects, regression.
- **Release.** Release report with a go/no-go recommendation. The owner decides.
- **Operate and maintain.** Every fix gets a regression case.

## Practices

### Capability probe
Applies when: before planning execution.
Do: run `python scripts/qa_probe.py <project>`; it writes what the environment can run (language runtimes, browser, load tool, network) so you know what to run and what to hand over.
Evidence: `docs/quality/environment.md`.

### Risk-based strategy
Applies when: Standard and High-assurance (Light: happy path, key negatives and anything that can lose data).
Do: for each category decide applicable or not, with the reason, and the depth from risk (likelihood times impact). Categories:
1 happy-path workflows; 2 edge cases and negative testing; 3 data integrity and CRUD; 4 API and third-party integrations; 5 regression; 6 layout and responsiveness; 7 navigation and user flow; 8 accessibility; 9 error messaging; 10 authentication and authorization; 11 common vulnerabilities; 12 data protection; 13 load and stress; 14 speed and resource usage; 15 cross-browser and cross-device; 16 deployment and configuration; 17 concurrency and race conditions; 18 backup, restore and recovery; 19 install, upgrade and data migration; 20 localization and time zones.
Tier sets the floor: Light 1, 2, 3 and 11 where input is untrusted; Standard every category that applies; High-assurance every category, with not-applicable reasons reviewed.
Evidence: the strategy table in `docs/quality/TEST_CASES.md` (generated) and "Not applicable: <category> because <reason>" decisions.

### Test design techniques
Applies when: writing any case. Name the technique in the case: equivalence classes, boundary values, decision tables, state transitions, error guessing, exploratory charters. Every must-have requirement gets a normal, an edge and a failure case; high-risk requirements (money, personal data, permissions, data loss, concurrency) also get negative and abuse cases.

### Cases before build, sized by risk
Applies when: always. Design the cases for a phase's requirements before the Developer builds them, so the Developer builds against them; write just in time per phase, not the whole catalog up front. Each case: ID, requirement IDs, title, technique, preconditions, steps, expected result, type (manual or automated and where), risk, `regression` tag, status, last run, commit.
Evidence: `docs/quality/test-cases.json` is the source of truth; `TEST_CASES.md` is generated from it by `scripts/check_quality.py --render`.

### Independent verification
Applies when: Standard and High-assurance for every task; Light for the release.
Do: generate a packet with `python scripts/qa_packet.py <project> <task>` (specification, cases, build; no Developer notes), review in a fresh session, run the cases, then add exploratory and negative cases of your own.

### Evidence
Applies when: a case is run, in every tier.
Do: a case is PASS only with a run date, the commit and a command or output excerpt. Anything not run is NOT RUN with the exact steps for the owner. Never mark a case PASS from reading code. Mutation testing (or deleting an assertion to see the test fail) is applied to the highest-risk automated cases in Standard and High-assurance where the stack supports it.

### Defects
Applies when: a case fails or exploration finds a problem.
Do: record in `docs/quality/defects.json`: ID, title, steps, expected, actual, requirement and case IDs, severity (critical: data loss, security breach or system unusable; major: a main flow broken, workaround costly; minor: a flow works with friction or a cosmetic fault with function intact; trivial), found in, status. QA sets severity; the Product Manager sets priority P1/P2/P3 with the owner. Each fix gets a retest and a regression case.

### Release report
Applies when: Standard and High-assurance at release (Light: three lines in the decision log).
Do: `docs/quality/RELEASE_REPORT.md`: scope tested, results by category, open defects by severity, NOT RUN items, residual risk, go/no-go recommendation. Default criteria: no open critical or major defect, every must-have case passed, every NOT RUN explicitly accepted by the owner. The owner decides; in High-assurance shipping with an open critical defect needs written risk acceptance.

### Starter templates
Applies when: the stack supports them and the category applies. Use `assets/templates/quality/` for browser smoke, accessibility and load checks; adapt, do not invent a framework.

## Folder
`docs/quality/`: Light keeps only the decision-log lines; Standard has `test-cases.json`, `defects.json`, generated summaries and `RELEASE_REPORT.md`; High-assurance adds `environment.md` and the reviewed strategy.

## Pushback
Skipping verification: list the cases that would not run and the risks. Shipping with an open critical defect: show the defect and its impact. A requirement with no testable form: send it back to the BA with the vague word.
