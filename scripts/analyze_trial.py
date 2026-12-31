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
GATES = {'handoff', 'review', 'summary', 'fast-path', 'phase'}
VERIFIED = {'yes', 'no', 'partial', 'unverified'}
DECISION_ID = re.compile(r'\bD-(\d+)\b')
DECISION_RANGE = re.compile(r'\bD-(\d+)\s*(?:through|to|-|–|—)\s*(?:D-)?(\d+)\b', re.I)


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

    asked = [e for e in entries if e['kind'] == 'question']
    gates = [e for e in asked if e['fields'].get('Gate', '').lower() in GATES]
    for e in asked:
        gate = e['fields'].get('Gate')
        if gate and gate.lower() not in GATES:
            findings.append(f'{e["id"]}: unknown Gate "{gate}" ({", ".join(sorted(GATES))})')
    first = entries[0] if entries and entries[0]['kind'] == 'session' else None
    stats['startedMidProject'] = bool(first and first['fields'].get('Started', '').lower().startswith('mid'))
    questions = [e for e in asked if e not in gates]
    stats['gatePrompts'] = len(gates)
    per_role = Counter(e['role'] for e in questions)
    stats['questionsPerRole'] = dict(per_role)
    budgets = {}
    for e in asked:
        for needed in ('Question', 'Why', 'Recommended', 'Alternatives'):
            if not e['fields'].get(needed):
                findings.append(f'{e["id"]} ({e["role"]}): question lacks {needed}')
        if e in gates:
            continue
        match = re.match(r'(\d+)\s*/\s*(\d+)', e['fields'].get('Budget', ''))
        if match:
            budgets[e['role']] = int(match[2])
        elif 'Budget' not in e['fields'] and not re.match(r'\d+\s*/\s*\d+', e['fields'].get('Coverage', '')):
            findings.append(f'{e["id"]} ({e["role"]}): question lacks Budget (or Coverage n/m for the Business Analyst)')
    for role, total in budgets.items():
        if per_role[role] > total:
            findings.append(f'{role}: asked {per_role[role]} questions against a stated budget of {total}')

    # one question per turn, and each answered and recorded before the next question
    pending = None
    opening_request = bool(entries and entries[0]['kind'] == 'session')  # the owner's first prompt is not an answer to a question
    for e in entries:
        if e['kind'] == 'question':
            if pending:
                findings.append(f'{pending["id"]}: question not answered before {e["id"]} was asked')
            pending = e
        elif e['kind'] == 'answer':
            if not pending and not opening_request:
                findings.append(f'{e["id"]}: answer with no open question')
            opening_request = False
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
    offered = any(e['kind'] == 'question' and e['fields'].get('Gate', '').lower() == 'fast-path' for e in entries)
    if best >= 4 and 'fast-path' not in choices and not offered:
        findings.append(f'The owner took the recommendation {best} times in a row and the fast path was never offered (offer it after three)')
    elif best >= 6 and 'fast-path' not in choices:
        findings.append(f'The owner took the recommendation {best} times in a row and declined or ignored the fast path')
    if stats['startedMidProject']:
        findings_note = 'Journal started mid-project: earlier decisions are outside the journal and cannot be verified'
        stats['note'] = findings_note
    if decisive and not any(c != 'recommended' for c in decisive) and len(decisive) >= 8:
        findings.append('No answer departed from the recommendation, so adaptive branching is unproven')

    handoffs = [e for e in entries if e['kind'] == 'handoff']
    stats['handoffs'] = len(handoffs)
    seen_approvals = {}
    for e in handoffs:
        approval = e['fields'].get('Approval', '')
        if not approval:
            findings.append(f'{e["id"]}: handoff without the owner\'s approval')
        elif approval.strip().lower() in ('1', 'yes', 'ok', 'approve', 'approved', 'go ahead'):
            pass  # short replies legitimately repeat
        elif approval.strip().lower() in seen_approvals:
            findings.append(f'{e["id"]}: handoff Approval repeats the one at {seen_approvals[approval.strip().lower()]}; '
                            'ask the owner again or record "not asked: <reason>" instead of copying the earlier approval')
        if approval:
            seen_approvals.setdefault(approval.strip().lower(), e['id'])
        for needed in ('From', 'To', 'Settled', 'Open'):
            if needed not in e['fields']:
                findings.append(f'{e["id"]}: handoff lacks {needed}')
    for e in entries:
        if e['kind'] == 'research':
            first = (re.split(r'[^a-z]+', e['fields'].get('Verified', '').strip().lower()) or [''])[0]
            if first not in VERIFIED:
                findings.append(f'{e["id"]}: research lacks Verified (start with yes, no, partial or unverified; a note may follow)')
        if e['kind'] == 'check' and e['fields'].get('Result', '').upper() not in ('PASS', 'FAIL', 'NOT RUN'):
            findings.append(f'{e["id"]}: check lacks a valid Result')

    # senior-team framework evidence: tier decision recorded, and handoffs that cross a phase boundary say so
    decision_text = ' '.join(' '.join(e['fields'].values()) for e in entries if e['kind'] in ('decision', 'answer'))
    stats['tierRecorded'] = bool(re.search(r'\btier\b', decision_text, re.I))
    if len(handoffs) >= 3 and not stats['tierRecorded'] and not stats['startedMidProject']:
        findings.append('No journal entry records the assurance tier (Light, Standard or High-assurance); the Product Manager proposes it and the owner confirms')
    na = [e for e in entries if e['kind'] == 'decision' and 'not applicable' in ' '.join(e['fields'].values()).lower()]
    stats['notApplicableRecords'] = len(na)

    roles = Counter(e['role'] for e in entries)
    stats['entriesPerRole'] = dict(roles)
    notes = {'deviation': [], 'observation': [], 'error': []}
    for e in entries:
        if e['kind'] in notes:
            body = '; '.join(f'{k}: {v}' for k, v in e['fields'].items())
            notes[e['kind']].append(f'{e["id"]} ({e["role"]}): {body}')
    return stats, findings, notes


def decision_ids(text):
    ids = {int(m[1]) for m in DECISION_ID.finditer(text)}
    return ids


def referenced_decisions(value):
    ids = {int(m[1]) for m in DECISION_ID.finditer(value)}
    for m in DECISION_RANGE.finditer(value):
        low, high = int(m[1]), int(m[2])
        if low <= high and high - low < 200:
            ids |= set(range(low, high + 1))
    return ids


def cross_check(root, entries):
    """Findings that compare the journal with the project's own documents."""
    findings = []
    log = root / 'docs/DECISIONS.md'
    if not log.is_file():
        return findings
    text = log.read_text(encoding='utf-8')
    known = decision_ids(text)
    for e in entries:
        if e['kind'] in ('decision', 'answer'):
            missing = sorted(referenced_decisions(e['fields'].get('Recorded', '')) - known)
            if missing:
                findings.append(f'{e["id"]}: records D-{missing[0]:03d}' + (f' and {len(missing) - 1} more' if len(missing) > 1 else '')
                                + ' that docs/DECISIONS.md does not contain')
    line = re.search(r'^\s*Security and privacy:\s*(.+)$', text, re.M | re.I)
    if not line:
        findings.append('docs/DECISIONS.md has no "Security and privacy:" status line (raised, or not needed and why)')
    elif line[1].strip().lower().startswith('raised') and not any(e['role'] == 'DevOps/Security' for e in entries):
        findings.append('The decision log says security and privacy was raised, but no DevOps/Security entry exists in the journal')
    return findings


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
    out.append(f'Handoffs: {stats["handoffs"]}; gate prompts (not counted as questions): {stats["gatePrompts"]}')
    if stats.get('note'):
        out.append(f'Note: {stats["note"]}' + (f' ({stats["legacyWords"]} words kept in trial-log/legacy)' if stats.get('legacyWords') else ''))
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
    findings += cross_check(root, entries)
    counts, warnings = document_report(root)
    legacy = root / 'trial-log/legacy'
    stats['legacyWords'] = sum(len(f.read_text(encoding='utf-8', errors='replace').split())
                               for f in legacy.rglob('*') if f.is_file()) if legacy.is_dir() else 0
    if args.json:
        print(json.dumps({'stats': stats, 'findings': findings, 'notes': notes, 'documents': counts, 'warnings': warnings}, indent=2))
    else:
        print(render(stats, findings, notes, counts, warnings))
    return 1 if findings else 0


if __name__ == '__main__':
    raise SystemExit(main())
