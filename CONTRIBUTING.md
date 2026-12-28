# Contributing

Read [AGENTS.md](AGENTS.md), [maintenance](docs/MAINTENANCE.md) and relevant skill references. Discuss significant workflow or contract changes before implementation. Use synthetic data only; never submit private resumes, credentials or proprietary project records.

Create a focused branch from `master`, update the skill/resources/tests together, and run:

```bash
python scripts/test_checker.py
python scripts/test_check_skill.py
python scripts/test_check_doc_freshness.py
python scripts/test_analyze_trial.py
python scripts/check_skill.py
python scripts/check_repository.py examples/golden --baseline
git diff --check
```

For substantive changes, add a Markdown engineering record under `docs/changes/` using the [task record template](assets/templates/TASK_RECORD.md) as a guide; adapt headings to the change and document actual results. Update CHANGELOG under Unreleased; release preparation moves the applicable entries into a dated version section. Review staged changes and use Conventional Commits with a meaningful scope. Reference an issue ID if one exists. No direct changes to `master`, force pushes, or merges without owner review. Use the PR template. Local verification does not substitute for hosted CI or independent review. Do not claim compatibility with an agent without testing it.

Contributions to this repository are provided under its [MIT License](LICENSE). Preserve applicable copyright and permission notices, including those in reused third-party material.
