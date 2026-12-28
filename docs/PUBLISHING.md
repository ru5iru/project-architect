# Publish Project Architect to GitHub

The skill repository is [ru5iru/project-architect](https://github.com/ru5iru/project-architect), with `master` as its integration branch. This guide covers the skill distribution; generated projects have their own Git, licensing and release decisions.

## 1. Prepare and verify the change

Inspect the existing clone before making changes. Keep its history and origin; do not reinitialize Git or create a replacement repository.

```bash
git status --short --branch
git remote -v
git log -5 --oneline
python scripts/test_checker.py
python scripts/test_check_skill.py
python scripts/test_check_doc_freshness.py
python scripts/test_analyze_trial.py
python scripts/check_skill.py
python scripts/check_repository.py examples/golden --baseline
git diff --check
```

Follow [CONTRIBUTING.md](../CONTRIBUTING.md) for a focused branch and review against `master`. Keep [LICENSE](../LICENSE) in the distribution and follow [licensing](LICENSING.md) for notices and third-party material. Never include credentials or private project data.

## 2. Prepare the tag and source archive

Follow the [maintenance checklist](MAINTENANCE.md) to synchronize the version, changelog, installation examples and verification evidence. Commit the intended changes, create the authorized annotated tag, and verify an archive of that exact commit. Retain LICENSE and the full skill directory, including dotfiles, references and templates.

## 3. Publish when authorized

Publish a release branch, merge a PR, publish a tag and create a GitHub Release only within the owner's authorization. To publish the selected tag:

```bash
git push origin refs/tags/v1.1.0
```

A local tag must be published before remote tag-based installation works. For a separately authorized GitHub Release, select the existing tag, use the matching CHANGELOG section for notes, attach the verified ZIP, and disclose unrun agent evaluations. Do not claim hosted CI or independent approval from local test results. Share the [installation guide](INSTALLATION.md) with users.

## Repository safeguards

Where supported, protect `master` with required PRs and CI checks, block force pushes/deletions, and require review when a separate reviewer is available. Keep workflow token permissions read-only unless a workflow needs more. These are recommendations, not claims about configured GitHub settings. Review available dependency and secret-scanning alerts.
