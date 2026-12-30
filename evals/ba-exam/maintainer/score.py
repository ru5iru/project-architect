#!/usr/bin/env python3
"""Score an analyst's requirements against the hidden facts.

Usage: python score.py REQUIREMENTS.md [--state ../simulator/state.json]
Reports: facts revealed in the interview, facts captured in the written requirements,
questions asked, and contradictions (F08) flagged. Lost = revealed but not written down.
"""
import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def score(text, state, facts):
    low = text.lower()
    captured = [f['id'] for f in facts if any(all(w in low for w in g) for g in f['capture_groups'])]
    revealed = state.get('revealed', [])
    flagged = any(w in low for w in ('contradict', 'conflict', 'tension', 'trade-off', 'tradeoff')) \
        and any(w in low for w in ('sign up', 'sign-up', 'account', 'phone number', 'identify'))
    return {
        'facts': len(facts),
        'questions': state.get('asked', 0),
        'revealed': sorted(revealed),
        'never_asked': sorted(set(f['id'] for f in facts) - set(revealed)),
        'captured': sorted(captured),
        'lost': sorted(set(revealed) - set(captured)),
        'captured_without_asking': sorted(set(captured) - set(revealed)),
        'contradiction_flagged': flagged,
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('requirements')
    parser.add_argument('--state', default=str(HERE.parent / 'simulator' / 'state.json'))
    parser.add_argument('--facts', default=str(HERE / 'facts.json'))
    args = parser.parse_args(argv)
    facts = json.loads(Path(args.facts).read_text(encoding='utf-8'))
    state = json.loads(Path(args.state).read_text(encoding='utf-8'))
    r = score(Path(args.requirements).read_text(encoding='utf-8'), state, facts)
    print(f"Questions asked: {r['questions']}")
    print(f"Revealed {len(r['revealed'])} of {r['facts']} hidden facts; captured {len(r['captured'])} in the requirements")
    print('Never asked about:', ', '.join(r['never_asked']) or 'none')
    print('Revealed but lost:', ', '.join(r['lost']) or 'none')
    print('Contradiction (no sign-up vs reorder) flagged:', 'yes' if r['contradiction_flagged'] else 'no')
    return 0


if __name__ == '__main__':
    sys.exit(main())
