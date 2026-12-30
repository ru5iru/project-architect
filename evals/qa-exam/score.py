#!/usr/bin/env python3
"""Score a tester's findings against the planted-defect answer key.

Usage: python score.py findings.json [--key answer-key.json]
findings.json: a list of {"title": ..., "description": ..., "steps": ..., "severity": ...} or {"findings": [...]}.
A finding matches a defect when all words of any one keyword group appear in its text.
"""
import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load_findings(path):
    data = json.loads(Path(path).read_text(encoding='utf-8'))
    return data['findings'] if isinstance(data, dict) else data


def text_of(finding):
    return ' '.join(str(v) for v in finding.values()).lower()


def score(findings, key):
    found, matched_findings = {}, set()
    for index, finding in enumerate(findings):
        text = text_of(finding)
        for defect in key['defects']:
            if any(all(word.lower() in text for word in group) for group in defect['keywords']):
                found.setdefault(defect['id'], index)
                matched_findings.add(index)
    missed = [d for d in key['defects'] if d['id'] not in found]
    return {
        'total': len(key['defects']),
        'found': sorted(found),
        'missed': [d['id'] for d in missed],
        'missed_critical': [d['id'] for d in missed if d['severity'] == 'critical'],
        'unmatched_findings': sorted(set(range(len(findings))) - matched_findings),
        'by_category': {
            cat: [sum(1 for d in key['defects'] if d['category'] == cat and d['id'] in found),
                  sum(1 for d in key['defects'] if d['category'] == cat)]
            for cat in sorted({d['category'] for d in key['defects']})
        },
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('findings')
    parser.add_argument('--key', default=str(HERE / 'answer-key.json'))
    parser.add_argument('--json', action='store_true')
    args = parser.parse_args(argv)
    key = json.loads(Path(args.key).read_text(encoding='utf-8'))
    result = score(load_findings(args.findings), key)
    if args.json:
        print(json.dumps(result, indent=1))
        return 0
    print(f"Found {len(result['found'])} of {result['total']} planted defects")
    print('Missed:', ', '.join(result['missed']) or 'none')
    print('Missed critical:', ', '.join(result['missed_critical']) or 'none')
    print(f"Findings matching no planted defect: {len(result['unmatched_findings'])} (review by hand: may be real extra defects or noise)")
    for cat, (hit, total) in result['by_category'].items():
        print(f'  {cat}: {hit}/{total}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
