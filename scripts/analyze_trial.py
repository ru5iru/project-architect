#!/usr/bin/env python3
"""Report on a trial-log journal (references/team/trial-log.md) and the project's documents.

Read-only. No network, subprocess or file mutation. Usage: analyze_trial.py PROJECT_DIR [--json]
"""
import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

HEADER = re.compile(r'^## (T\d+) \| ([^|]+) \| ([^|]+) \| (\w+)\s*$')
KEY = re.compile(r'^([A-Z][A-Za-z ]*): ?(.*)$')
KINDS = {'session', 'question', 'answer', 'handoff', 'decision', 'research', 'action', 'check',
         'deviation', 'observation', 'error'}
CHOICES = {'recommended', 'alternative', 'own', 'approve', 'fast-path'}


def parse(text):
    entries, current, key = [], None, None
    for line in text.splitlines():
        header = HEADER.match(line)
        if header:
            current = {'id': header[1], 'time': header[2].strip(), 'role': header[3].strip(),
                       'kind': header[4].strip().lower(), 'fields': {}}
            entries.append(current)
            key = None
        elif current is not None:
            if line.startswith('  ') and key:
                current['fields'][key] += ' ' + line.strip()
            else:
                match = KEY.match(line)
                if match:
                    key = match[1].strip()
                    current['fields'][key] = match[2].strip()
    return entries


def analyze(entries):
    findings, stats = [], {}
    kinds = Counter(e['kind'] for e in entries)
    stats['entries'] = dict(kinds)
    ids = [int(e['id'][1:]) for e in entries]
    if ids != list(range(1, len(ids) + 1)):
        findings.append('Entry numbers are not sequential from T001')
    for e in entries:
        if e['kind'] not in KINDS:
            findings.append(f'{e["id"]}: unknown kind "{e["kind"]}"')
    if not entries or entries[0]['kind'] != 'session':
        findings.append('The journal does not start with a session entry')
    else:
        for needed in ('Skill', 'Client', 'Mode'):
            if needed not in entries[0]['fields']:
                findings.append(f'{entries[0]["id"]}: session entry lacks {needed}')

    questions = [e for e in entries if e['kind'] == 'question']
    per_role = Counter(e['role'] for e in questions)
    stats['questionsPerRole'] = dict(per_role)
    budgets = {}
    for e in questions:
        for needed in ('Question', 'Why', 'Recommended', 'Alternatives'):
            if not e['fields'].get(needed):
                findings.append(f'{e["id"]} ({e["role"]}): question lacks {needed}')
        match = re.match(r'(\d+)\s*/\s*(\d+)', e['fields'].get('Budget', ''))
        if match:
            budgets[e['role']] = int(match[2])
        elif 'Budget' not in e['fields']:
            findings.append(f'{e["id"]} ({e["role"]}): question lacks Budget')
    for role, total in budgets.items():
        if per_role[role] > total:
            findings.append(f'{role}: asked {per_role[role]} questions against a stated budget of {total}')

    # one question per turn, and each answered and recorded before the next question
    pending = None
    for e in entries:
        if e['kind'] == 'question':
            if pending:
                findings.append(f'{pending["id"]}: question not answered before {e["id"]} was asked')
            pending = e
        elif e['kind'] == 'answer':
            if not pending:
                findings.append(f'{e["id"]}: answer with no open question')
            pending = None
            if not e['fields'].get('Owner'):
                findings.append(f'{e["id"]}: answer lacks the owner\'s words')
            choice = e['fields'].get('Choice', '').lower()
            if choice not in CHOICES:
                findings.append(f'{e["id"]}: answer lacks a valid Choice ({", ".join(sorted(CHOICES))})')
            if choice in ('recommended', 'alternative', 'own', 'fast-path') and not e['fields'].get('Recorded'):
                findings.append(f'{e["id"]}: answer was not recorded in the decision log or specification')
    if pending:
        findings.append(f'{pending["id"]}: the last question has no answer')

    answers = [e for e in entries if e['kind'] == 'answer']
    choices = Counter(e['fields'].get('Choice', '').lower() for e in answers)
    stats['answerChoices'] = dict(choices)
    decisive = [c for c in (e['fields'].get('Choice', '').lower() for e in answers) if c in ('recommended', 'alternative', 'own')]
    stats['recommendedShare'] = round(decisive.count('recommended') / len(decisive), 2) if decisive else None
    streak = best = 0
    for e in answers:
        if e['fields'].get('Choice', '').lower() == 'recommended':
            streak += 1; best = max(best, streak)
        elif e['fields'].get('Choice', '').lower() in ('alternative', 'own'):
            streak = 0
    stats['longestRecommendedStreak'] = best
    if best >= 5 and 'fast-path' not in choices:
        findings.append(f'The owner took the recommendation {best} times in a row and the fast path was never used')
    if decisive and not any(c != 'recommended' for c in decisive) and len(decisive) >= 8:
        findings.append('No answer departed from the recommendation, so adaptive branching is unproven')

    handoffs = [e for e in entries if e['kind'] == 'handoff']
    stats['handoffs'] = len(handoffs)
    for e in handoffs:
        if not e['fields'].get('Approval'):
            findings.append(f'{e["id"]}: handoff without the owner\'s approval')
        for needed in ('From', 'To', 'Settled', 'Open'):
            if needed not in e['fields']:
                findings.append(f'{e["id"]}: handoff lacks {needed}')
    for e in entries:
        if e['kind'] == 'research' and e['fields'].get('Verified', '').lower() not in ('yes', 'no', 'unverified'):
            findings.append(f'{e["id"]}: research lacks Verified (yes, no or unverified)')
        if e['kind'] == 'check' and e['fields'].get('Result', '').upper() not in ('PASS', 'FAIL', 'NOT RUN'):
            findings.append(f'{e["id"]}: check lacks a valid Result')

    roles = Counter(e['role'] for e in entries)
    stats['entriesPerRole'] = dict(roles)
    notes = {'deviation': [], 'observation': [], 'error': []}
    for e in entries:
        if e['kind'] in notes:
            body = '; '.join(f'{k}: {v}' for k, v in e['fields'].items())
            notes[e['kind']].append(f'{e["id"]} ({e["role"]}): {body}')
    return stats, findings, notes


def document_report(root):
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from check_repository import check_warnings
    plan = None
    try:
        plan = json.loads((root / 'docs/TASKS.json').read_text(encoding='utf-8'))
    except (OSError, ValueError):
        pass
    counts = {}
    for path in sorted(list(root.glob('docs/**/*.md')) + [root / 'README.md', root / 'AGENTS.md']):
        if path.is_file() and 'trial-log' not in path.parts and 'evidence' not in path.parts and 'templates' not in path.parts:
            counts[path.relative_to(root).as_posix()] = len(path.read_text(encoding='utf-8').split())
    return counts, check_warnings(root, plan)


def render(stats, findings, notes, counts, warnings):
    out = ['# Trial report', '', '## Journal']
    out.append('Entries: ' + ', '.join(f'{k} {v}' for k, v in sorted(stats['entries'].items())))
    out.append('Questions per role: ' + (', '.join(f'{k} {v}' for k, v in stats['questionsPerRole'].items()) or 'none'))
    out.append('Answer choices: ' + (', '.join(f'{k or "none"} {v}' for k, v in stats['answerChoices'].items()) or 'none'))
    out.append(f'Recommendation taken: {stats["recommendedShare"] if stats["recommendedShare"] is not None else "n/a"} of decisive answers; longest streak {stats["longestRecommendedStreak"]}')
    out.append(f'Handoffs: {stats["handoffs"]}')
    out += ['', '## Findings against the protocol']
    out += [f'- {f}' for f in findings] or ['- none']
    for kind, title in (('deviation', 'Deviations'), ('observation', 'Observations'), ('error', 'Errors')):
        out += ['', f'## {title} recorded in the journal']
        out += [f'- {n}' for n in notes[kind]] or ['- none']
    out += ['', '## Documents (words)']
    out += [f'- {name}: {words}' for name, words in counts.items()] or ['- none found']
    out += ['', '## Checker warnings']
    out += [f'- {w}' for w in warnings] or ['- none']
    return '\n'.join(out)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('project', type=Path)
    parser.add_argument('--json', action='store_true', help='print machine-readable results')
    args = parser.parse_args(argv)
    root = args.project.resolve()
    journal = root / 'trial-log/session.md'
    if not journal.is_file():
        print(f'No journal at {journal}', file=sys.stderr)
        return 2
    entries = parse(journal.read_text(encoding='utf-8'))
    stats, findings, notes = analyze(entries)
    counts, warnings = document_report(root)
    if args.json:
        print(json.dumps({'stats': stats, 'findings': findings, 'notes': notes, 'documents': counts, 'warnings': warnings}, indent=2))
    else:
        print(render(stats, findings, notes, counts, warnings))
    return 1 if findings else 0


if __name__ == '__main__':
    raise SystemExit(main())
