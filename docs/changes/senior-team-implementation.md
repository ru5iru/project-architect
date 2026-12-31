# Senior-team implementation (plan steps 1 to 14)

Implements [senior-team-requirement-and-plan.md](senior-team-requirement-and-plan.md) in one pull request, as the owner asked.

- Framework (step 1): tiers, phases and gates, applies-when, pushback, lifecycle, involvement table, owner defaults, upgrade script, analyzer and checker support.
- Playbooks (steps 2 to 4 and 7 to 14): `references/playbooks/` for the Product Manager, Business Analyst, QA, Developer, Architect, DevOps/Security, UX Designer, Data Engineer, Technical Writer, Estimator and Facilitator. Persona files stay short and load their playbook.
- QA tooling (step 4): `scripts/qa_probe.py`, `scripts/qa_packet.py`, `scripts/check_quality.py` (catalog and defect validation, generated summaries, PASS-needs-evidence, coverage and case-mix warnings), quality in `project_status.py`, templates in `assets/templates/quality/`.
- BA: adaptive coverage interview replaces the numeric budget; the analyzer accepts `Coverage: n/m`.
- Eval cases E44 to E60, all NOT RUN on real clients.
- Re-score (step 5): `docs/evals/BASELINE.md`.

Not done here because it needs the owner: step 6 (a real project trial, with QA run on the sample app), and running E44 to E60 on real clients. Later items stay later: domain packs, effort capture, review in a different model.
