#!/usr/bin/env python3
"""List or print the manual evaluation cases in references/eval-cases.json."""
import argparse
import json
import sys
from pathlib import Path

CASES = Path(__file__).resolve().parents[1] / 'references' / 'eval-cases.json'


def load(path=CASES):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def render(case):
    lines = [f"{case['id']}: {case['title']}", f"Mode: {case['mode']}    Minimum tier: {case['minTier']}"]
    if case.get('setup'):
        lines += ['', f"Setup: {case['setup']}"]
    lines += ['', 'Prompt:', case['prompt'], '', 'Expected:']
    lines += [f'  - {item}' for item in case['expect']]
    lines += ['', 'Fail if:'] + [f'  - {item}' for item in case['failIf']]
    lines += ['', 'Record in docs/COMPATIBILITY.md: client and version, date, skill revision, declared tier, PASS/FAIL/NOT RUN.']
    return '\n'.join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    sub.add_parser('list', help='List case IDs, titles and minimum tiers')
    show = sub.add_parser('show', help='Print one case')
    show.add_argument('id')
    args = parser.parse_args(argv)
    cases = load()['cases']
    if args.command == 'list':
        for c in cases:
            print(f"{c['id']}  {c['minTier']:<5}  {c['mode']:<16}  {c['title']}")
        return 0
    match = [c for c in cases if c['id'].lower() == args.id.lower()]
    if not match:
        print(f'Unknown case {args.id}. Run "list" to see the IDs.', file=sys.stderr)
        return 1
    print(render(match[0]))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
