# Maintenance and release guide

This repository maintains the planning skill, not a generated app. Keep the skill manifest concise and load details from references as needed. Change templates and the checker together when their contracts change. Maintain compatibility with existing generated projects or explain migrations; do not update a user's generated project automatically.

## Change workflow

Use a short-lived branch from current `master` (`fix/validator-invalid-plan`, `docs/install-guide`, `release/v1.1.0`). Make one coherent change, run both documented checks and `git diff --check`, review the diff, update the changelog and write a concise engineering record in `docs/changes/` for substantive changes. Record rationale, alternatives, practices, security, test commands/results and limitations. Use Conventional Commits (`fix(validator): reject malformed task statuses`, `docs(install): clarify clone setup`). Open a PR against `master` and wait for actual CI and owner approval before merge. See [CONTRIBUTING](../CONTRIBUTING.md).

## Release checklist

1. Retain the [MIT License](../LICENSE) and copyright notice in the distribution; review changed code, templates and examples for secrets, unsafe instructions and third-party notices.
2. Run `python scripts/test_checker.py`, `python scripts/test_check_skill.py`, `python scripts/check_skill.py`, `python scripts/check_repository.py examples/golden --baseline` and `git diff --check`; record the environment and actual results in [VERIFICATION.md](../VERIFICATION.md) and the engineering record.
3. Execute representative manual agent evaluation scenarios from [evaluation](../references/evaluation.md). Record agent/version, prompts, observed outputs and failures. If not run, say so.
4. Keep README, the dated CHANGELOG section and installation examples consistent with the selected version. Use SemVer for subsequent changes: breaking contract changes major, backward-compatible additions minor, fixes patch.
5. Commit only the intended release files and verify the exact commit. After owner authorization, create an annotated tag on that commit and build a source ZIP from tracked files. For version 1.1.0:

```bash
git tag -a v1.1.0 -m "Release Project Architect v1.1.0"
git -c core.autocrlf=false archive --format=zip --prefix=project-architect/ -o ../Project-Architect-v1.1.0.zip v1.1.0
```

The command-scoped `core.autocrlf=false` keeps committed line endings in the archive without changing Git configuration. Inspect the archive, confirm LICENSE is included, and run the checks from its extracted contents. Tag creation, tag publication, merging and creating a GitHub Release are separate actions; perform each only within the owner's authorization. Publish only the selected tag with `git push origin refs/tags/v1.1.0` when authorized. For an authorized GitHub Release, use that tag, attach the verified ZIP, and include the changelog and evaluation limitations. Use a reviewed corrective release or revert if problems arise; do not move shared tags or rewrite history.

## Compatibility and adoption

Existing-project modes are opt-in; do not automatically migrate generated projects or replace their checkers. Keep default greenfield validation and the all-TODO baseline intact. Brownfield mode supports explicit retirement/supersession and topological ordering independent of task IDs; migrate an existing canonical tracker only after review, including its checker, tests, task skill and quality commands. The optional previous-plan comparison is for planning-only changes, not implementation. Evaluate both new and existing-project scenarios and disclose any unrun evaluations.
