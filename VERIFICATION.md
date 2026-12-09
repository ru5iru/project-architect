# Verification — Project Architect 1.1.0 candidate

## Observed local checks

- Python 3.13.5; `python scripts/test_checker.py`: PASS, 20 tests (8 existing + 12 brownfield tests). Tests exercise structural contracts, dependency order, history comparison, supersession/retirement and baseline documents.
- `python scripts/check_skill.py`: PASS, skill manifest, distribution files, example greenfield backlog and relative Markdown links (not external URLs or anchors).
- `git diff --check`: PASS. The original greenfield workflow and 10 prior usage scenarios remain; added 6 scenarios for existing projects.
- Local distribution is a review candidate on `feat/brownfield-planning`, based on the prior README update. Packaging verification includes archive integrity, cloning the bundle, and applying the update patch to the previous commit.

## Not run / remaining gates

- Hosted GitHub Actions and branch protection: NOT RUN / not configured. The existing workflow uses read-only permissions, no persisted checkout credentials and version-tagged actions; review/pin full SHAs for stricter supply-chain security.
- Native agent skill installation, cross-client compatibility, live end-to-end greenfield/brownfield workflows and real legacy-project adoption: NOT RUN. See `references/evaluation.md`.
- Full security/legal review: NOT RUN. No license selected, no release tag, no remote changes or publication.

Structural checks do not establish Git history preservation, source behavior, owner approval, accuracy of findings or real CI; review actual diffs and evidence. For legacy projects retain the existing tracker or approve an adapter. See `docs/EXISTING_PROJECT_GUIDE.md` and `docs/changes/brownfield-planning.md`.
