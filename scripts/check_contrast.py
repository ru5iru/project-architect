#!/usr/bin/env python3
"""Check WCAG contrast for the colors in a UX document or for pairs given on the command line.

Read-only. Usage:
  check_contrast.py docs/UX.md          checks every `pair:` line of the ```tokens block
  check_contrast.py --pair "#17212B" "#F7F8FA" [--large]
Exit status 1 if any pair is below its minimum (4.5:1 text, 3:1 large text and UI parts).
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_repository import HEX_COLOR, MIN_CONTRAST, contrast_ratio, contrast_report


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('document', nargs='?', type=Path)
    parser.add_argument('--pair', nargs=2, metavar=('FOREGROUND', 'BACKGROUND'))
    parser.add_argument('--large', action='store_true', help='large text or interface part: 3:1')
    args = parser.parse_args(argv)
    failed = False
    if args.pair:
        for color in args.pair:
            if not HEX_COLOR.fullmatch(color):
                parser.error(f'{color} is not a #RGB or #RRGGBB color')
        kind = 'large' if args.large else 'text'
        ratio = contrast_ratio(*args.pair)
        ok = ratio >= MIN_CONTRAST[kind]
        print(f'{args.pair[0]} on {args.pair[1]}: {ratio:.2f}:1 {"PASS" if ok else "FAIL"} (needs {MIN_CONTRAST[kind]}:1)')
        return 0 if ok else 1
    if not args.document:
        parser.error('give a document or --pair')
    rows, problems = contrast_report(args.document.read_text(encoding='utf-8'))
    if not rows and not problems:
        print('No tokens block with pairs found.', file=sys.stderr)
        return 2
    for fg, bg, kind, ratio, ok in rows:
        print(f'{fg} on {bg} ({kind}): {ratio}:1 {"PASS" if ok else "FAIL"} (needs {MIN_CONTRAST[kind]}:1)')
        failed |= not ok
    for problem in problems:
        print(f'PROBLEM: {problem}')
        failed = True
    return 1 if failed else 0


if __name__ == '__main__':
    raise SystemExit(main())
