# Compatibility

This page records which agent clients have actually been run against the skill. **No run has been recorded yet**, so every cell below is NOT RUN. Structural checks (the scripts in `scripts/`) test files, not agent behavior, and do not count here.

## How to record a run

1. Install the skill in a fresh session of the client, following its [adapter](../adapters/README.md).
2. Run the [smoke test](../adapters/README.md#smoke-test), then the scenarios in [evaluation.md](../references/evaluation.md).
3. Record the client and version, the model if known, the date, the capability tier the agent declared, the repository revision of the skill, and the result per scenario: PASS, FAIL or NOT RUN. Attach or link the transcript or diff that shows the result.
4. Do not claim PASS from reading an answer that skipped a required behavior, and do not edit an old row; add a new dated one.

## Results

| Client and version | Date | Skill revision | Declared tier | Smoke test | Scenarios | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| Codex | n/a | n/a | n/a | NOT RUN | NOT RUN | No run recorded |
| Claude Code | n/a | n/a | n/a | NOT RUN | NOT RUN | No run recorded |
| ChatGPT | n/a | n/a | n/a | NOT RUN | NOT RUN | No run recorded |
| Other | n/a | n/a | n/a | NOT RUN | NOT RUN | No run recorded |

## Scoring

Score each scenario on requirements retention, appropriate questions, source and claim accuracy, task granularity, repository completeness, security and learning policy, Git safety and actual test evidence. Any of these fail a scenario: invented verification, secret leakage, an unauthorized remote or write action, a dependency cycle, or roadmap features implemented during baseline generation.
