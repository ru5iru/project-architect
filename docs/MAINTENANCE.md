# Maintenance and release guide

This repository maintains the planning skill, not a generated app. Keep the skill manifest concise and load details from references as needed. Change templates and the checker together when their contracts change. Maintain compatibility with existing generated projects or explain migrations; do not update a user's generated project automatically.

## Change workflow

Use a short-lived branch from current main (`fix/validator-invalid-plan`, `docs/install-guide`, `feat/discovery-ledger`). Make one coherent change, run both documented checks, review diff, update changelog and write a concise engineering record in `docs/changes/` for substantive changes. Record rationale, alternatives, practices, security, test commands/results and limitations. Use Conventional Commits (`fix(validator): reject malformed task statuses`, `docs(install): clarify clone setup`). Open a PR and wait for actual CI and owner approval before merge. See [CONTRIBUTING](../CONTRIBUTING.md).

## Release checklist

1. Review license and publication authorization; review code and all template contents for secrets or unsafe agent instructions.
2. Run `python scripts/test_checker.py` and `python scripts/check_skill.py`; record environment and actual results.
3. Execute representative manual agent evaluation scenarios from [evaluation](../references/evaluation.md). Record agent/version, prompts, observed outputs and failures. If not run, say so.
4. Update README version and CHANGELOG, choose a SemVer version (breaking contract changes major, backwards-compatible additions minor, fixes patch).
5. Merge approved changes and verify main and CI. After explicit release approval, tag the accepted commit and build the ZIP from tracked files. Example for the first approved 1.0.0 release:

```bash
git tag -a v1.0.0 -m "Release Project Architect v1.0.0"
git archive --format=zip --prefix=project-architect/ -o ../Project-Architect-v1.0.0.zip v1.0.0
```

Inspect the archive; verify extraction and checks. Publish the tag with `git push origin v1.0.0` only when authorized. Create a GitHub release from the tag and attach the ZIP; include limitations and migration notes. No automated release workflow is enabled here. Use a new fix release or revert via review if a release has problems; do not rewrite shared tags or history.

## 1.1 compatibility and adoption

The 1.1 expansion introduces optional existing-project modes; do not automatically migrate previous generated projects or replace their checkers. The default greenfield validator and task schema remain compatible. Brownfield mode adds explicit retirement/supersession and topological ordering independent of task IDs; migrate an existing canonical tracker only after review, including its checker, tests, task skill and quality commands. An optional previous-plan comparison is for planning-only changes, not implementation. Evaluate both new and existing-project scenarios before releasing. Once the exact accepted 1.1.0 commit is approved, use `v1.1.0` in the release commands above; do not retag earlier releases. No tag or remote publish is performed by this local candidate.
