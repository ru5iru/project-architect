# Verification — Project Architect 1.0.0

## Observed local checks

- Release checks dated 2026-12-09 on Windows with Python 3.13.14. Results below describe this release preparation; earlier observations remain in [engineering records](docs/changes/README.md).
- `python scripts/test_checker.py`: PASS, 20 tests (8 existing and 12 brownfield), exit 0. Covers structural contracts, invalid plans, dependency order, history comparison, supersession/retirement and adoption documents. Run outside the sandbox to allow temporary fixture access.
- `python scripts/check_skill.py`: PASS, exit 0; skill manifest, required distribution files (including LICENSE), sample greenfield backlog and relative Markdown links. External URLs and anchors are not checked.
- Isolated copied distribution: PASS with LICENSE present (exit 0); missing and empty LICENSE each rejected with `Missing/empty: LICENSE` (exit 1), as expected.
- `git diff --check`: PASS, exit 0; no whitespace errors.
- Source ZIP via `git -c core.autocrlf=false archive`: PASS, integrity, required dotfiles, byte-identical committed LICENSE, and exclusion of Git internals/caches. Both scripts also passed from extracted contents (20 checker tests; distribution check exit 0).

## Not run / remaining gates

- Hosted GitHub Actions and branch protection: NOT RUN in this local verification. The workflow declares read-only permissions and disables persisted checkout credentials; local checks do not establish hosted results or configured protections.
- Native agent skill installation, cross-client compatibility, live end-to-end greenfield/brownfield workflows and real legacy-project adoption: NOT RUN. See `references/evaluation.md`.
- Full security/legal review: NOT RUN. The owner selected the [MIT License](LICENSE); this licensing decision does not establish a security audit or third-party license review.

Structural checks do not establish Git history preservation, source behavior, owner approval, accuracy of findings or real CI; review actual diffs and evidence. For legacy projects retain the existing tracker or approve an adapter. See `docs/EXISTING_PROJECT_GUIDE.md` and `docs/changes/brownfield-planning.md`.
