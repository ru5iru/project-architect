# Trial mode

While the skill is in its testing phase, every session records a complete journal so the owner and the maintainer can verify what the skill did and improve it. Trial mode is on by default in this version. The owner can say "trial mode off" at any time, and it is recorded in the log's session entry.

## At intake

1. Say that trial mode is on, that the journal contains the conversation word for word and that it will sit in the project folder, so nothing secret should be typed into it. Offer to turn it off.
2. Create `trial-log/README.md` from [TRIAL_LOG.md](../../assets/templates/optional/TRIAL_LOG.md) (it explains the entry format) and `trial-log/session.md` with a `session` entry: skill name, version (from this skill's `metadata.version`) and commit if known, client, mode, capability tier, roles in play, external skills, trial mode on.

## During the session

Append an entry before moving on, in this order within a turn: the `question` as shown, the `answer` verbatim, then the `decision`, `research`, `action`, `check`, `error`, `deviation` and `observation` entries that arose. Log the fast-path offer as a `question` with `Gate: fast-path`. Log a `handoff` entry at every role change, with the owner's own words as `Approval`. A review, summary, phase-boundary or handoff prompt is a `question` with `Gate:` set (`handoff`, `review`, `summary`, `fast-path` or `phase`), so the analyzer does not count it against the role's budget. Log each command and its real result as a `check` or `action`. Log every skill rule you could not follow, or found unclear, as a `deviation` or `observation`, at the time.

Roles that run as separate agents (QA's review) write their own entries to the same journal, with their role, or return them to the facilitator to append.

## Starting mid-project

If the skill is updated while a project is under way, start the journal anyway: put the earlier decision log and documents in `trial-log/legacy/` (relative paths only, no secrets), set `Started: mid-project` in the session entry and log a `deviation` saying what is missing. Condense the live documents to the lean form; the snapshots stay in the trial folder and are deleted with it.

## Not project documentation

The journal is the evidence the owner shares with the skill's author, so it travels with the project: it is committed and included in any ZIP or bundle, and `.gitignore` must not exclude it unless the owner asks. It holds verbatim conversation, so check it for secrets and absolute paths before handing it over. An agent that thinks it should be kept out of version control asks the owner and, if they agree, still delivers the journal beside the project. The owner deletes it before any publication or release.

`trial-log/` is not counted as a project document and is not part of the lean documentation set. Nothing in the project's other files may depend on it. When the trial ends the folder is deleted; the project stays complete without it.

## Verifying a session

`python scripts/analyze_trial.py <project folder>` reads the journal and the project's documents and reports: questions per role against their budgets (gate prompts counted apart), whether each question had a reason, a recommendation and alternatives, one question per turn, answers recorded before the next question, how often the owner took the recommendation, handoffs and their approvals (a copied approval is flagged), journal decisions that the decision log does not contain, whether the Security and privacy line exists, document sizes against budgets, and every deviation and observation. Bring the report with the journal when reviewing the skill.

Framework evidence: log the assurance tier as a `decision`, each phase boundary as a `handoff` whose prompt has `Gate: phase`, and each skipped practice as a `decision` starting "Not applicable:" (see [framework.md](framework.md)).

The Business Analyst's questions carry `Coverage: n/m` (dimensions covered so far) instead of `Budget`; the analyzer accepts either.
