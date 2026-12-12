#!/usr/bin/env python3
"""Warn when design documents have not changed while many tasks were completed.

Reads Git history (one `git` subprocess per call, read-only). A document that
stays untouched across many new task records is probably describing a product
that no longer exists. This is a heuristic, not proof: some documents are
legitimately stable. Exit 0 unless --strict is given.
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

DESIGN_DOCS = ['README.md', 'AGENTS.md', 'docs/PROJECT_SPECIFICATION.md', 'docs/ARCHITECTURE.md',
               'docs/DATA_MODEL.md', 'docs/INTERFACE_CONTRACTS.md', 'docs/SECURITY_PRIVACY.md',
               'docs/TEST_STRATEGY.md']
RECORD = re.compile(r'^docs/evidence/[A-Z]{2,8}-\d{3,}\.md$')


class GitError(Exception):
    pass


def git(root, *args):
    try:
        done = subprocess.run(['git', '-C', str(root), *args], capture_output=True, text=True, check=False)
    except OSError as exc:
        raise GitError(f'git is not available: {exc}')
    if done.returncode != 0:
        raise GitError(done.stderr.strip() or f'git {" ".join(args)} failed')
    return done.stdout


def records_added_since(root, commit):
    names = git(root, 'diff', '--name-only', '--diff-filter=A', f'{commit}..HEAD', '--', 'docs/evidence').split('\n')
    return sum(1 for n in names if RECORD.match(n))


def stale_documents(root, min_records=10, docs=DESIGN_DOCS):
    """Return [(document, task records added since its last change)] at or above the threshold."""
    if git(root, 'rev-parse', '--is-shallow-repository').strip() == 'true':
        raise GitError('the repository is a shallow clone; fetch full history first (git fetch --unshallow)')
    stale = []
    for doc in docs:
        if not (Path(root) / doc).is_file():
            continue
        last = git(root, 'log', '-1', '--format=%H', '--', doc).strip()
        if not last:
            continue  # untracked or uncommitted: nothing to compare
        count = records_added_since(root, last)
        if count >= min_records:
            stale.append((doc, count))
    return sorted(stale, key=lambda item: -item[1])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root', nargs='?', type=Path, default=Path.cwd())
    parser.add_argument('--min-records', type=int, default=10,
                        help='warn when this many task records were added since the last change (default: %(default)s)')
    parser.add_argument('--strict', action='store_true', help='exit 1 when any document is flagged')
    args = parser.parse_args()
    try:
        stale = stale_documents(args.root, args.min_records)
    except GitError as exc:
        print(f'ERROR: {exc}', file=sys.stderr)
        return 2
    if not stale:
        print(f'OK: no listed document is {args.min_records} or more task records behind.')
        return 0
    print(f'WARNING: documents unchanged across {args.min_records} or more new task records '
          '(heuristic; confirm each still matches the product):')
    for doc, count in stale:
        print(f'  {doc}: {count} task records added since its last change')
    return 1 if args.strict else 0


if __name__ == '__main__':
    raise SystemExit(main())
