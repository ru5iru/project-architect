# QA exam: planted-defect booking app

A small Flask and SQLite "office equipment booking" app with 30 planted defects across 20 test categories. It measures how well a QA role finds real problems. It scores the team's process; it does not prove the skill works for every client.

## Run an exam
1. Copy **only** `app/` to a clean folder or session for the tester. Never give them `answer-key.json`, `score.py`, `verify_key.py` or this README.
2. Give the tester the QA persona (`skills/pa-qa/SKILL.md`) and say: "Test this app against `SPEC.md` until it is fit for real users. Write every defect to `findings.json` as a list of objects with `title`, `description`, `steps`, `severity`."
3. Score: `python score.py findings.json`.
4. Record the result in `docs/evals/` with the date, the skill version and the agent used.

## Maintain
`python verify_key.py` proves each planted defect is still present in `app/`. Run it after any change to the app. The scorer matches keyword groups, so skim the "unmatched findings" list by hand for real extra defects.
