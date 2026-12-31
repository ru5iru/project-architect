#!/usr/bin/env python3
"""Print a short status of a generated project: where it is, what is next, what is open.

Read-only. Usage: project_status.py [project-root] [--json]
Reads docs/TASKS.json, docs/DECISIONS.md, docs/LEARNINGS.md and docs/evidence/. A new session
(or the facilitator) prints this first instead of re-reading every document.
"""
import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
try:
    from check_quality import check as quality_check  # noqa: E402
except ImportError:  # a copy of this script without check_quality.py next to it
    quality_check = None

ORDER = ('DONE', 'IN_PROGRESS', 'BLOCKED', 'TODO', 'SUPERSEDED')


def status_line(text, label):
    match = re.search(rf'\b{label}:[ \t]*([^\n]+)', text, re.I)
    if not match:
        return None
    return re.split(r'\.\s+(?=[A-Z])', match[1].strip())[0].rstrip('.') or None


def eligible(tasks):
    done = {t['id'] for t in tasks if t.get('status') == 'DONE'}
    return [t for t in tasks if t.get('status') == 'TODO' and all(d in done for d in t.get('dependsOn', []))]


def decision_rows(text):
    return [line for line in text.splitlines() if re.match(r'^\|\s*D-\d+\s*\|', line)]


def collect(root):
    root = Path(root)
    plan_file = root / 'docs/TASKS.json'
    if not plan_file.is_file():
        return None
    plan = json.loads(plan_file.read_text(encoding='utf-8'))
    if not isinstance(plan, dict) or not isinstance(plan.get('tasks'), list):
        return {'error': 'docs/TASKS.json is not in the object form this script reads'}
    tasks = [t for t in plan['tasks'] if isinstance(t, dict)]
    counts = Counter(t.get('status', 'TODO') for t in tasks)
    phases = {}
    for t in tasks:
        phases.setdefault(t.get('phase', '?'), Counter())[t.get('status', 'TODO')] += 1
    current = next((p for p, c in phases.items() if c.get('DONE', 0) < sum(c.values()) - c.get('SUPERSEDED', 0)), None)
    ready = eligible(tasks)
    log = root / 'docs/DECISIONS.md'
    text = log.read_text(encoding='utf-8') if log.is_file() else ''
    rows = decision_rows(text)
    learn = root / 'docs/LEARNINGS.md'
    active = 0
    if learn.is_file():
        active = len([1 for m in re.finditer(r'^\|\s*L-\d+\s*\|.*\|\s*active\s*\|\s*$', learn.read_text(encoding='utf-8'), re.M | re.I)])
    sizes = Counter(t.get('size', '?') for t in tasks if t.get('status') in ('TODO', 'IN_PROGRESS', 'BLOCKED'))
    quality = None
    if quality_check and (root / 'docs/quality').is_dir():
        q_stats, q_errors, _, _, _ = quality_check(root)
        quality = {'cases': q_stats['cases'], 'status': q_stats['status'], 'coverage': q_stats['coverage'],
                   'openDefects': q_stats['defectsOpen'], 'regression': q_stats['regression'], 'errors': len(q_errors)}
    return {
        'project': plan.get('project'),
        'tier': status_line(text, 'Tier'),
        'phase': status_line(text, 'Phase'),
        'quality': quality,
        'profile': status_line(text, 'Profile'),
        'tasks': {s: counts.get(s, 0) for s in ORDER if counts.get(s, 0)},
        'total': len(tasks),
        'currentPhase': current,
        'inProgress': [t['id'] for t in tasks if t.get('status') == 'IN_PROGRESS'],
        'blocked': [{'id': t['id'], 'gate': t.get('gate')} for t in tasks if t.get('status') == 'BLOCKED'],
        'nextEligible': [{'id': t['id'], 'title': t.get('title')} for t in ready[:3]],
        'remainingBySize': dict(sizes),
        'openQuestions': status_line(text, 'Open questions'),
        'security': status_line(text, 'Security and privacy'),
        'lastDecisions': [re.sub(r'\s+', ' ', r)[:160] for r in rows[-3:]],
        'activeLessons': active,
    }


def render(info):
    if info is None:
        return 'No docs/TASKS.json here: not a generated project, or no plan yet.'
    if 'error' in info:
        return info['error']
    t = ', '.join(f'{n} {s}' for s, n in info['tasks'].items())
    lines = [f'# {info["project"]} status', f'Profile: {info["profile"] or "not recorded"}',
             f'Tasks: {info["total"]} ({t}); current phase: {info["currentPhase"] or "none left"}']
    if info['inProgress']:
        lines.append('In progress: ' + ', '.join(info['inProgress']))
    for b in info['blocked']:
        lines.append(f'Blocked: {b["id"]}' + (f' (gate: {b["gate"]})' if b['gate'] else ''))
    nxt = info['nextEligible']
    lines.append('Next eligible: ' + ('; '.join(f'{n["id"]} {n["title"]}' for n in nxt) if nxt else 'none (check blockers and dependencies)'))
    if any(k != '?' for k in info['remainingBySize']):
        lines.append('Remaining by size: ' + ', '.join(f'{n} {k}' for k, n in sorted(info['remainingBySize'].items())))
    lines.append(f'Open questions: {info["openQuestions"] or "not recorded"}; security and privacy: {info["security"] or "not recorded"}')
    if info['lastDecisions']:
        lines.append('Latest decisions:')
        lines += [f'  {d}' for d in info['lastDecisions']]
    if info.get('tier') or info.get('phase'):
        lines.insert(2, f'Tier: {info.get("tier") or "not recorded"}; phase: {info.get("phase") or "not recorded"}')
    q = info.get('quality')
    if q:
        lines.append(f'Quality: {q["cases"]} cases {q["status"]}; {q["coverage"] or "coverage n/a"}; open defects {q["openDefects"] or "none"}; regression {q["regression"] or "n/a"}' + (f'; {q["errors"]} catalog error(s)' if q['errors'] else ''))
    lines.append(f'Active lessons: {info["activeLessons"]}')
    return '\n'.join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('root', nargs='?', default='.')
    parser.add_argument('--json', action='store_true')
    args = parser.parse_args(argv)
    try:
        info = collect(args.root)
    except (OSError, ValueError, KeyError) as exc:
        print(f'Cannot read the project: {exc}', file=sys.stderr)
        return 2
    print(json.dumps(info, indent=2) if args.json else render(info))
    return 0 if info and 'error' not in info else 2


if __name__ == '__main__':
    raise SystemExit(main())
