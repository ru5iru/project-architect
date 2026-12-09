# MIT licensing and release documentation

## Implementation and rationale

Add the standard MIT text in root [LICENSE](../../LICENSE), using the existing Git author's name, Rusiru Rathmina, and the 2026 copyright year. The owner explicitly selected MIT. Add LICENSE to the distribution check so packages missing the notice fail validation.

Align README, CHANGELOG, installation, maintenance, publishing and verification documentation with version 1.0.0. Use the actual repository URL and `master` integration branch. Explain detached-HEAD updates for tag-based installs and preserve notices in archives and copied material. Replace stale candidate/licensing statements, retain earlier test observations as historical records, and correct the brownfield feature's base revision from Git history.

## Decisions, alternatives and practices

- Use the unmodified MIT terms rather than a custom permission statement or a different license; the owner chose the license and the root text is authoritative. Source: [Open Source Initiative](https://opensource.org/license/mit), checked 2026-12-09.
- Keep the skill's licensing separate from an owner's generated application and third-party dependencies. Copied Project Architect material retains its notices.
- Keep the existing greenfield/brownfield contracts and tests unchanged. Reuse the standard-library distribution validator; no new dependency or design pattern is needed.
- Prepare the change on a focused release branch and commit the intended files before annotating the verified release commit. Document tag creation, remote publication, PR integration and GitHub Releases as separate actions.

## Failure and security considerations

A missing license notice would make the distribution incomplete; the checker now requires a nonempty LICENSE. Documentation must not imply that the skill chooses an application's license or that structural validation proves agent behavior, security, hosted CI or owner review. Do not move existing tags or include credentials, caches or Git internals in archives. Historical verification remains distinguishable from current results.

## Verification

- Windows, Python 3.13.14, 2026-12-09: `python scripts/test_checker.py` — PASS, 20 tests (8 existing and 12 brownfield), exit 0. Run outside the sandbox for temporary fixture access; the generated-project checker was unchanged.
- `python scripts/check_skill.py` — PASS, exit 0: manifest, required files, sample backlog and relative Markdown links.
- Isolated distribution checks — PASS: LICENSE present passed (exit 0); missing and empty LICENSE each failed with `Missing/empty: LICENSE` (exit 1), as expected. The source tree was unchanged by these negative checks.
- `git diff --check` — PASS, exit 0, no whitespace errors.
- Committed source archive — PASS: ZIP integrity, required files/dotfiles, exact MIT license bytes, and exclusion of Git internals/caches. Both scripts passed from extracted contents (20 checker tests and distribution validation, exit 0). An initial byte comparison detected Windows CRLF conversion; `git -c core.autocrlf=false archive` preserves committed line endings, and the maintenance example now uses this command-scoped setting.

## Learning and limitations

Release preparation must align the license text, package contents, installation commands and version references. A pinned installation needs a different update command from a branch-tracking clone. Preserve historical evidence while directing readers to current licensing and verification.

Native skill installation, cross-client compatibility, full agent evaluation and hosted CI are NOT RUN in this local verification. See [VERIFICATION.md](../../VERIFICATION.md) for scope and results.
