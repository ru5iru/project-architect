#!/usr/bin/env python3
"""Validate and summarize docs/quality/ (test catalog and defect register).

Usage: check_quality.py PROJECT_DIR [--render] [--json]
Errors (exit 1): malformed JSON, a PASS without run date, commit and evidence, bad enums, duplicate IDs.
Warnings: must-have (release MVP) requirement without a case, unknown requirement IDs, high-risk requirement with no
negative or abuse case, a catalog with only happy-path cases, stale generated summaries, NOT RUN count.
--render writes docs/quality/TEST_CASES.md and DEFECTS.md from the JSON (the JSON is the source of truth).
"""
import argparse
import json
import sys
from collections import Counter
from pathlib import Path

STATUS = {'NOT RUN', 'PASS', 'FAIL', 'BLOCKED'}
KINDS = {'normal', 'edge', 'failure', 'negative', 'abuse', 'exploratory'}
NEGATIVE = {'negative', 'abuse', 'failure'}
SEVERITY = ['critical', 'major', 'minor', 'trivial']
PRIORITY = {'P1', 'P2', 'P3'}
DEFECT_STATUS = {'open', 'fixed', 'verified', 'closed', 'deferred'}
HEADER_CASES = '<!-- Generated from test-cases.json by scripts/check_quality.py --render. Do not edit. -->\n'
HEADER_DEFECTS = '<!-- Generated from defects.json by scripts/check_quality.py --render. Do not edit. -->\n'


def load(path, key):
    if not path.is_file():
        return None, []
    try:
        data = json.loads(path.read_text(encoding='utf-8'))
    except ValueError as exc:
        return None, [f'{path.name}: not valid JSON ({exc})']
    if not isinstance(data, dict) or not isinstance(data.get(key), list):
        return None, [f'{path.name}: expected an object with a "{key}" list']
    return data[key], []


def plan_requirements(root):
    plan = root / 'docs/TASKS.json'
    if not plan.is_file():
        return {}
    try:
        data = json.loads(plan.read_text(encoding='utf-8'))
    except ValueError:
        return {}
    reqs = data.get('requirements', []) if isinstance(data, dict) else []
    return {r['id']: r for r in reqs if isinstance(r, dict) and isinstance(r.get('id'), str)}


def check(root):
    root = Path(root)
    qdir = root / 'docs/quality'
    errors, warnings = [], []
    cases, e1 = load(qdir / 'test-cases.json', 'cases')
    defects, e2 = load(qdir / 'defects.json', 'defects')
    errors += e1 + e2
    reqs = plan_requirements(root)
    stats = {'cases': 0, 'status': {}, 'defectsOpen': {}, 'coverage': None, 'regression': {}}
    if cases is not None:
        seen = set()
        for c in cases:
            cid = c.get('id', '?') if isinstance(c, dict) else '?'
            if not isinstance(c, dict) or not c.get('id'):
                errors.append('a test case has no id')
                continue
            if cid in seen:
                errors.append(f'{cid}: duplicate case id')
            seen.add(cid)
            if c.get('status', 'NOT RUN') not in STATUS:
                errors.append(f'{cid}: status must be one of {", ".join(sorted(STATUS))}')
            if c.get('kind', 'normal') not in KINDS:
                errors.append(f'{cid}: kind must be one of {", ".join(sorted(KINDS))}')
            if not c.get('requirements'):
                warnings.append(f'{cid}: no requirement IDs (cases trace to requirements)')
            if c.get('status') == 'PASS':
                for need in ('lastRun', 'commit', 'evidence'):
                    if not c.get(need):
                        errors.append(f'{cid}: PASS needs {need} (run date, commit and a command or output excerpt)')
            for rid in c.get('requirements', []):
                if reqs and rid not in reqs:
                    warnings.append(f'{cid}: unknown requirement {rid}')
        stats['cases'] = len(cases)
        stats['status'] = dict(Counter(c.get('status', 'NOT RUN') for c in cases if isinstance(c, dict)))
        by_req = {}
        for c in cases:
            if isinstance(c, dict):
                for rid in c.get('requirements', []):
                    by_req.setdefault(rid, []).append(c)
        must = [rid for rid, r in reqs.items() if r.get('release') == 'MVP']
        for rid in must:
            if rid not in by_req:
                warnings.append(f'{rid}: must-have requirement has no test case')
        if must:
            passing = [rid for rid in must if by_req.get(rid) and all(c.get('status') == 'PASS' for c in by_req[rid])]
            stats['coverage'] = f'{len(passing)}/{len(must)} must-have requirements fully passing'
        for rid, r in reqs.items():
            if r.get('risk') == 'high' and rid in by_req and not any(c.get('kind') in NEGATIVE for c in by_req[rid]):
                warnings.append(f'{rid}: high-risk requirement has no negative, failure or abuse case')
        if len(cases) >= 3 and all(c.get('kind', 'normal') == 'normal' for c in cases if isinstance(c, dict)):
            warnings.append('every case is a normal (happy-path) case; add edge, failure and negative cases')
        regression = [c for c in cases if isinstance(c, dict) and 'regression' in c.get('tags', [])]
        stats['regression'] = dict(Counter(c.get('status', 'NOT RUN') for c in regression))
        if stats['status'].get('NOT RUN'):
            warnings.append(f'{stats["status"]["NOT RUN"]} case(s) NOT RUN: the release report must list them for the owner to accept')
    if defects is not None:
        seen = set()
        for d in defects:
            did = d.get('id', '?') if isinstance(d, dict) else '?'
            if not isinstance(d, dict) or not d.get('id'):
                errors.append('a defect has no id')
                continue
            if did in seen:
                errors.append(f'{did}: duplicate defect id')
            seen.add(did)
            if d.get('severity') not in SEVERITY:
                errors.append(f'{did}: severity must be one of {", ".join(SEVERITY)}')
            if d.get('priority') and d['priority'] not in PRIORITY:
                errors.append(f'{did}: priority must be P1, P2 or P3')
            if d.get('status', 'open') not in DEFECT_STATUS:
                errors.append(f'{did}: status must be one of {", ".join(sorted(DEFECT_STATUS))}')
            if d.get('status') in ('fixed', 'verified', 'closed') and not d.get('regressionCase'):
                warnings.append(f'{did}: fixed defect has no regressionCase')
        stats['defectsOpen'] = dict(Counter(d.get('severity') for d in defects if isinstance(d, dict) and d.get('status', 'open') in ('open', 'fixed')))
    return stats, errors, warnings, cases or [], defects or []


def render_cases(cases):
    counts = Counter(c.get('status', 'NOT RUN') for c in cases)
    lines = [HEADER_CASES, '# Test cases\n', 'Summary: ' + ', '.join(f'{n} {s}' for s, n in sorted(counts.items())) + f' (total {len(cases)})\n',
             '| ID | Requirements | Title | Kind | Risk | Status | Last run |', '|---|---|---|---|---|---|---|']
    for c in cases:
        lines.append(f"| {c.get('id')} | {', '.join(c.get('requirements', []))} | {c.get('title', '')} | {c.get('kind', 'normal')} | {c.get('risk', '')} | {c.get('status', 'NOT RUN')} | {c.get('lastRun', '')} |")
    return '\n'.join(lines) + '\n'


def render_defects(defects):
    counts = Counter((d.get('severity'), d.get('status', 'open')) for d in defects)
    lines = [HEADER_DEFECTS, '# Defects\n', 'Summary: ' + (', '.join(f'{n} {sev} {st}' for (sev, st), n in sorted(counts.items(), key=lambda i: (SEVERITY.index(i[0][0]) if i[0][0] in SEVERITY else 9, i[0][1]))) or 'none') + f' (total {len(defects)})\n',
             '| ID | Severity | Priority | Status | Title | Cases |', '|---|---|---|---|---|---|']
    for d in defects:
        lines.append(f"| {d.get('id')} | {d.get('severity')} | {d.get('priority', '')} | {d.get('status', 'open')} | {d.get('title', '')} | {', '.join(d.get('cases', []))} |")
    return '\n'.join(lines) + '\n'


def stale(root, cases, defects):
    out = []
    qdir = Path(root) / 'docs/quality'
    for name, render, data in (('TEST_CASES.md', render_cases, cases), ('DEFECTS.md', render_defects, defects)):
        path = qdir / name
        if path.is_file() and path.read_text(encoding='utf-8') != render(data):
            out.append(f'docs/quality/{name} does not match its JSON; run check_quality.py --render')
    return out


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('root')
    parser.add_argument('--render', action='store_true')
    parser.add_argument('--json', action='store_true')
    args = parser.parse_args(argv)
    root = Path(args.root)
    if not (root / 'docs/quality').is_dir():
        print('No docs/quality/ here (Light tier keeps its quality notes in the decision log).')
        return 0
    stats, errors, warnings, cases, defects = check(root)
    if args.render and not errors:
        (root / 'docs/quality/TEST_CASES.md').write_text(render_cases(cases), encoding='utf-8')
        (root / 'docs/quality/DEFECTS.md').write_text(render_defects(defects), encoding='utf-8')
    elif not errors:
        warnings += stale(root, cases, defects)
    if args.json:
        print(json.dumps({'stats': stats, 'errors': errors, 'warnings': warnings}, indent=1))
    else:
        for e in errors:
            print('ERROR:', e)
        for w in warnings:
            print('WARN:', w)
        print(f'Cases {stats["cases"]} {stats["status"]}; coverage {stats["coverage"] or "n/a"}; open defects {stats["defectsOpen"] or "none"}; regression {stats["regression"] or "n/a"}')
    return 1 if errors else 0


if __name__ == '__main__':
    sys.exit(main())
