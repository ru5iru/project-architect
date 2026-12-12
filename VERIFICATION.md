# Verification — Project Architect 1.1.0

## 1.1.0 release preparation

Observed 2026-12-12 on Linux 6.18 with Python 3.11.18 and 3.13.18, in a cloud sandbox, for the commit `cb92e53` (branch `release/v1.1.0`).

- All three test files, `check_skill.py` and the golden check: PASS on Python 3.11.18 (35, 22 and 6 tests).
- Source ZIP via `git -c core.autocrlf=false archive` of `cb92e53`: LICENSE and dotfiles present, no `.git`. From the extracted contents the three test files (35, 22, 6 tests), `check_skill.py` and the golden check passed (Python 3.13.18).
- Not run: hosted CI on the release commit, the tag, any GitHub Release, every agent client and all 22 evaluation cases. The earlier plan to wait for one real client result before releasing was waived by the owner.

## 1.1.0 changes: vertical slices and living documents (branch `improve/vertical-slices-and-living-docs`)

Observed 2026-12-12 on Linux 6.18, Python 3.11.18 and 3.13.18, in a cloud sandbox.

- `python scripts/test_checker.py`: PASS on both versions, 35 tests (22 earlier plus 13 for surfaces, record sections and the legacy-plan message).
- `python scripts/test_check_skill.py`: PASS on both, 22 tests.
- `python scripts/test_check_doc_freshness.py`: PASS on both, 6 tests (temporary Git repositories).
- `python scripts/check_skill.py` and `python scripts/check_repository.py examples/golden --baseline`: PASS on both.
- `git diff --check`: PASS.
- Against a real project (ResumeForge, full history, 196 task records): `check_doc_freshness.py` flagged seven design documents never updated since the baseline. `check_repository.py` still rejects its array-shaped plan, now with the legacy-tracker message.
- NOT RUN: hosted CI for this branch, every agent client, and all 22 evaluation cases. The new surface rule was not replayed against ResumeForge's original plan, and ResumeForge itself was read, not built or run.

## 1.1.0 changes: agent-neutral skill (branch `improve/agent-neutral-skill`)

Observed 2026-12-10 on Linux 6.18 with Python 3.13.18, in a cloud sandbox. These describe the working tree after the branch's commits, not the 1.0.0 release.

- `python scripts/test_checker.py`: PASS, 22 tests (the 20 above plus two for `--skill-dir`).
- `python scripts/test_check_skill.py`: PASS, 22 tests (front matter, template coverage, anchors, evaluation cases, golden example).
- `python scripts/check_skill.py`: PASS, exit 0; adds template coverage, evaluation cases, Markdown heading anchors and front matter validation to the checks listed below.
- `python scripts/check_repository.py examples/golden --baseline`: PASS, exit 0.
- `git diff --check`: PASS, exit 0.
- Negative check: changing one README link to a missing anchor made `check_skill.py` fail with `missing anchor`, exit 1; the change was reverted.
- Python 3.11: `test_checker.py` and `test_check_skill.py` (22 tests each), `check_skill.py` and the golden check pass on Python 3.11.18 as well as 3.13.18. Hosted CI has not run.
- Install paths and invocation for Claude Code were checked against its published documentation, not by running it.

Not run for these changes: hosted GitHub Actions (including the new `master` trigger and the Python 3.11 and 3.13 jobs), every agent client, and all 19 evaluation cases. `docs/COMPATIBILITY.md` lists each as NOT RUN.

## Observed local checks (1.0.0 release preparation)

- Release checks dated 2026-12-09 on Windows with Python 3.13.14. Results below describe this release preparation; earlier observations remain in [engineering records](docs/changes/README.md).
- `python scripts/test_checker.py`: PASS, 20 tests (8 existing and 12 brownfield), exit 0. Covers structural contracts, invalid plans, dependency order, history comparison, supersession/retirement and adoption documents. Run outside the sandbox to allow temporary fixture access.
- `python scripts/check_skill.py`: PASS, exit 0; skill manifest, required distribution files (including LICENSE), sample greenfield backlog and relative Markdown links. External URLs and anchors were not checked in 1.0.0; anchors are now checked (see above).
- Isolated copied distribution: PASS with LICENSE present (exit 0); missing and empty LICENSE each rejected with `Missing/empty: LICENSE` (exit 1), as expected.
- `git diff --check`: PASS, exit 0; no whitespace errors.
- Source ZIP via `git -c core.autocrlf=false archive`: PASS, integrity, required dotfiles, byte-identical committed LICENSE, and exclusion of Git internals/caches. Both scripts also passed from extracted contents (20 checker tests; distribution check exit 0).

## Not run / remaining gates

- Hosted GitHub Actions and branch protection: NOT RUN in this local verification. The workflow declares read-only permissions and disables persisted checkout credentials; local checks do not establish hosted results or configured protections.
- Native agent skill installation, cross-client compatibility, live end-to-end greenfield/brownfield workflows and real legacy-project adoption: NOT RUN. See `references/evaluation.md`.
- Full security/legal review: NOT RUN. The owner selected the [MIT License](LICENSE); this licensing decision does not establish a security audit or third-party license review.

Structural checks do not establish Git history preservation, source behavior, owner approval, accuracy of findings or real CI; review actual diffs and evidence. For legacy projects retain the existing tracker or approve an adapter. See `docs/EXISTING_PROJECT_GUIDE.md` and `docs/changes/brownfield-planning.md`.
