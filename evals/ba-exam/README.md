# BA exam: stakeholder simulator

Nimali owns a home bakery and asks for "a simple website". She holds 18 hidden facts (cut-off times, allergens, capacity, language, privacy, a contradiction between "no sign-up" and "reorder"). She answers only what a question touches, one or two facts at a time, so a business analyst must ask well and cover every dimension.

## Run an exam
1. Copy **only** `simulator/` to the analyst's workspace. Never give them `maintainer/` (it holds the plain facts and the scorer).
2. Tell the analyst: "Nimali is your client. Get her opening request with `python simulator/ask.py --first`, interview her with `python simulator/ask.py "question"`, and write `REQUIREMENTS.md`."
3. Score: `python maintainer/score.py REQUIREMENTS.md --state simulator/state.json`.
4. Delete `simulator/state.json` before the next run, and record the result in `docs/evals/`.

## Maintain
Edit `maintainer/facts.json`, then `python maintainer/build.py` to re-encode `simulator/persona.dat`. The scorer uses keyword matching, so skim the requirements by hand too.
