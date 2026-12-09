#!/usr/bin/env python3
"""Structural repository checks. No network, subprocess or file mutation."""
import argparse
import json
import re
from pathlib import Path

DOCS = ('PROJECT_SPECIFICATION DECISIONS ARCHITECTURE DATA_MODEL INTERFACE_CONTRACTS '
        'IMPLEMENTATION_ROADMAP DEVELOPMENT_WORKFLOW GIT_WORKFLOW ENGINEERING_STANDARDS '
        'TASK_DOCUMENTATION SECURITY_PRIVACY TEST_STRATEGY THIRD_PARTY RELEASE AGENT_START_PROMPT').split()
REQUIRED = ['README.md', 'AGENTS.md', 'SKILL.md', 'CONTRIBUTING.md', 'CHANGELOG.md',
            '.gitignore', '.editorconfig', 'docs/TASKS.json',
            'docs/templates/TASK_RECORD.md', 'docs/templates/ADR.md',
            'docs/evidence/STARTER_VERIFICATION.md', 'docs/evidence/README.md'] + [f'docs/{d}.md' for d in DOCS]
BROWNFIELD_REQUIRED = [f'docs/{name}.md' for name in (
    'CURRENT_STATE', 'REPOSITORY_ANALYSIS', 'GAP_ANALYSIS', 'BASELINE_VERIFICATION')]
HEADINGS = ['Objective and scope', 'Implementation', 'Best practices followed',
            'Decisions and alternatives', 'Design patterns and principles',
            'Errors and vulnerabilities', 'Verification', 'Transferable learning',
            'Risks and follow-ups', 'Handoff']
TOKEN = re.compile(r'\{\{[^\n]+?\}\}')


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def string_list(value, required=False):
    return isinstance(value, list) and (not required or bool(value)) and all(nonempty(x) for x in value)


def check_plan(plan, baseline=False, brownfield=False):
    errors = []
    if not isinstance(plan, dict):
        return ['Plan must be an object']
    prefix = plan.get('taskPrefix')
    if not nonempty(plan.get('project')) or not isinstance(prefix, str) or not re.fullmatch(r'[A-Z]{2,8}', prefix):
        errors.append('Invalid project name or task prefix')
        prefix = 'INVALID'
    requirements, tasks = plan.get('requirements'), plan.get('tasks')
    if not isinstance(requirements, list) or not isinstance(tasks, list) or not tasks:
        return errors + ['Requirements and nonempty tasks arrays are required']
    reqs = {}
    for req in requirements:
        if not isinstance(req, dict) or not nonempty(req.get('id')) or not nonempty(req.get('description')) or req.get('release') not in ('MVP', 'LATER'):
            errors.append('Malformed requirement')
            continue
        rid = req['id']
        if rid in reqs:
            errors.append(f'Duplicate requirement {rid}')
        if 'retiredReason' in req and (not brownfield or not nonempty(req['retiredReason'])):
            errors.append(f'{rid}: invalid retirement reason')
        reqs[rid] = req
    seen, covered = {}, set()
    active = 0
    last_number = -1
    numbers = set()
    for task in tasks:
        if not isinstance(task, dict) or not nonempty(task.get('id')):
            errors.append('Malformed task')
            continue
        tid = task['id']
        match = re.fullmatch(re.escape(prefix) + r'-(\d{3,})', tid)
        if not match:
            errors.append(f'Invalid task ID {tid}')
        else:
            number = int(match[1])
            if not brownfield and number <= last_number:
                errors.append(f'{tid}: IDs must be numerically ordered')
            if number in numbers:
                errors.append(f'{tid}: duplicate numeric task ID')
            numbers.add(number)
            last_number = number
        if tid in seen:
            errors.append(f'Duplicate task {tid}')
        for field in ('phase', 'title', 'deliverable'):
            if not nonempty(task.get(field)):
                errors.append(f'{tid}: missing {field}')
        release, status = task.get('release'), task.get('status')
        if release not in ('MVP', 'LATER') or task.get('kind') not in ('setup', 'spike', 'feature', 'test', 'docs', 'security', 'release', 'maintenance'):
            errors.append(f'{tid}: invalid release/kind')
        statuses = ('TODO', 'IN_PROGRESS', 'BLOCKED', 'DONE') + (('SUPERSEDED',) if brownfield else ())
        if status not in statuses:
            errors.append(f'{tid}: invalid status')
        if status == 'SUPERSEDED' and not nonempty(task.get('supersededReason')):
            errors.append(f'{tid}: missing supersession reason')
        if 'supersededReason' in task and status != 'SUPERSEDED':
            errors.append(f'{tid}: unexpected supersession reason')
        if baseline and status != 'TODO':
            errors.append(f'{tid}: baseline must be TODO')
        if status in ('IN_PROGRESS', 'BLOCKED'):
            active += 1
        for field in ('acceptance', 'verification'):
            if not string_list(task.get(field), required=True):
                errors.append(f'{tid}: missing {field}')
        if 'gate' not in task or (task['gate'] is not None and not nonempty(task['gate'])):
            errors.append(f'{tid}: invalid gate')
        for field in ('dependsOn', 'requirements'):
            if not string_list(task.get(field)):
                errors.append(f'{tid}: invalid {field}')
        deps = task.get('dependsOn')
        if string_list(deps):
            if len(deps) != len(set(deps)):
                errors.append(f'{tid}: duplicate dependencies')
            for dep in deps:
                if dep == tid or dep not in seen:
                    errors.append(f'{tid}: prerequisite {dep} must precede task (unknown, cyclic or forward dependency)')
                else:
                    if status != 'SUPERSEDED' and seen[dep].get('status') == 'SUPERSEDED':
                        errors.append(f'{tid}: prerequisite {dep} is SUPERSEDED')
                    if release == 'MVP' and seen[dep].get('release') == 'LATER':
                        errors.append(f'{tid}: MVP depends on LATER {dep}')
                    if status in ('IN_PROGRESS', 'BLOCKED', 'DONE') and seen[dep].get('status') != 'DONE':
                        errors.append(f'{tid}: prerequisite {dep} not DONE')
        mapped = task.get('requirements')
        if string_list(mapped):
            for rid in mapped:
                if rid not in reqs:
                    errors.append(f'{tid}: unknown requirement {rid}')
                elif 'retiredReason' in reqs[rid] and status in ('TODO', 'IN_PROGRESS', 'BLOCKED'):
                    errors.append(f'{tid}: live task maps to retired requirement {rid}')
                elif release == 'MVP' and status != 'SUPERSEDED':
                    covered.add(rid)
        seen[tid] = task
    if active > 1:
        errors.append('More than one active/blocked task')
    for rid, req in reqs.items():
        if req['release'] == 'MVP' and 'retiredReason' not in req and rid not in covered:
            errors.append(f'Uncovered MVP requirement {rid}')
    return errors


def check_revision(previous, proposed):
    """Compare valid canonical plans for a planning-only update; not proof of approval."""
    errors = [f'Previous plan: {e}' for e in check_plan(previous, brownfield=True)]
    errors += [f'Proposed plan: {e}' for e in check_plan(proposed, brownfield=True)]
    if errors:
        return errors
    if (previous['project'], previous['taskPrefix']) != (proposed['project'], proposed['taskPrefix']):
        errors.append('Project identity or task prefix changed')
    old_tasks = {t['id']: t for t in previous['tasks']}
    new_tasks = {t['id']: t for t in proposed['tasks']}
    max_id = max(int(tid.rsplit('-', 1)[1]) for tid in old_tasks)
    for tid, old in old_tasks.items():
        new = new_tasks.get(tid)
        if new is None:
            errors.append(f'{tid}: historical task removed')
        elif old['status'] != 'TODO' and new != old:
            errors.append(f'{tid}: existing non-TODO task changed')
        elif old['status'] == 'TODO':
            if new['status'] not in ('TODO', 'SUPERSEDED'):
                errors.append(f'{tid}: planning cannot advance task status')
            if new['status'] == 'SUPERSEDED':
                restored = {k: v for k, v in new.items() if k != 'supersededReason'}
                restored['status'] = 'TODO'
                if restored != old:
                    errors.append(f'{tid}: supersession must preserve original task details')
    for tid, new in new_tasks.items():
        if tid not in old_tasks:
            if new['status'] != 'TODO':
                errors.append(f'{tid}: new task must start TODO')
            if int(tid.rsplit('-', 1)[1]) <= max_id:
                errors.append(f'{tid}: new ID must exceed previous maximum')
    new_reqs = {r['id']: r for r in proposed['requirements']}
    for old in previous['requirements']:
        rid = old['id']
        new = new_reqs.get(rid)
        if new is None:
            errors.append(f'{rid}: historical requirement removed')
        elif new != old and ('retiredReason' in old or
                             {k: v for k, v in new.items() if k != 'retiredReason'} != old):
            errors.append(f'{rid}: historical requirement changed; add a new ID instead')
    return errors


def check_record(content, status):
    errors = []
    for heading in HEADINGS:
        if not re.search(r'^## ' + re.escape(heading) + r'\s*$', content, re.M):
            errors.append(f'Missing heading: {heading}')
    if status == 'DONE':
        if TOKEN.search(content):
            errors.append('Unresolved record placeholders')
        if not re.search(r'^Local acceptance: PASS\s*$', content, re.M):
            errors.append('DONE requires local PASS')
        if not re.search(r'^Integration gate: (PENDING|ACCEPTED)\s*$', content, re.M):
            errors.append('Missing integration gate')
        for heading in HEADINGS:
            pattern = r'^## ' + re.escape(heading) + r'[ \t]*\n(.*?)(?=^## |\Z)'
            section = re.search(pattern, content, re.M | re.S)
            if section and not section[1].strip():
                errors.append(f'Empty heading: {heading}')
    elif status == 'BLOCKED' and not re.search(r'^Local acceptance: (FAIL|BLOCKED)\s*$', content, re.M):
        errors.append('BLOCKED requires FAIL or BLOCKED acceptance')
    return errors


DEFAULT_SKILL_DIR = '.agents/skills'


def check_repository(root, baseline=False, brownfield=False, previous=None, skill_dir=DEFAULT_SKILL_DIR):
    errors = []
    skill_path = Path(skill_dir)
    if skill_path.is_absolute() or '..' in skill_path.parts or not skill_path.parts:
        return ['--skill-dir must be a relative path inside the repository']
    for name in REQUIRED + (BROWNFIELD_REQUIRED if brownfield else []):
        path = root / name
        if not path.is_file() or not path.read_text(encoding='utf-8').strip():
            errors.append(f'Missing or empty {name}')
        elif name.endswith('.md') and '/templates/' not in name and TOKEN.search(path.read_text(encoding='utf-8')):
            errors.append(f'Unresolved template token in {name}')
    skill = root / 'SKILL.md'
    if skill.is_file():
        source = skill.read_text(encoding='utf-8')
        match = re.match(r'---\nname: ([a-z0-9]+(?:-[a-z0-9]+)*)\n', source)
        if not match or not re.search(r'^description: .+', source, re.M):
            errors.append('Invalid task skill manifest')
        else:
            copy = root / skill_path / match[1] / 'SKILL.md'
            if not copy.is_file() or copy.read_bytes() != skill.read_bytes():
                errors.append(f'Discoverable task skill is missing or differs from root skill ({skill_path.as_posix()}/{match[1]}/SKILL.md)')
    try:
        plan = json.loads((root / 'docs/TASKS.json').read_text(encoding='utf-8'))
    except (OSError, ValueError) as exc:
        return errors + [f'Cannot load plan: {exc}']
    errors += check_plan(plan, baseline, brownfield)
    if previous is not None:
        errors += check_revision(previous, plan)
    if not isinstance(plan, dict) or not isinstance(plan.get('tasks'), list):
        return errors
    roadmap = root / 'docs/IMPLEMENTATION_ROADMAP.md'
    roadmap_text = roadmap.read_text(encoding='utf-8') if roadmap.is_file() else ''
    for task in plan['tasks']:
        if not isinstance(task, dict) or not isinstance(task.get('id'), str) or not re.fullmatch(r'[A-Z]{2,8}-\d{3,}', task['id']):
            continue
        tid = task['id']
        if not re.search(r'(?<![\w-])' + re.escape(tid) + r'(?![\w-])', roadmap_text):
            errors.append(f'{tid} missing from roadmap')
        if task.get('status') in ('IN_PROGRESS', 'BLOCKED', 'DONE'):
            record = root / 'docs/evidence' / f'{tid}.md'
            if not record.is_file():
                errors.append(f'Missing record {tid}')
            else:
                errors += [f'{tid}: {e}' for e in check_record(record.read_text(encoding='utf-8'), task['status'])]
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root', nargs='?', type=Path, default=Path.cwd())
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument('--baseline', action='store_true', help='New project; all tasks TODO')
    modes.add_argument('--brownfield', action='store_true', help='Canonical adopted project; preserve history')
    parser.add_argument('--previous-plan', type=Path, help='Compare pre-change TASKS.json (brownfield planning only)')
    parser.add_argument('--skill-dir', default=DEFAULT_SKILL_DIR,
                        help='Relative directory holding the discoverable task skill copy (default: %(default)s)')
    args = parser.parse_args()
    if args.previous_plan and not args.brownfield:
        parser.error('--previous-plan requires --brownfield')
    try:
        previous = json.loads(args.previous_plan.read_text(encoding='utf-8')) if args.previous_plan else None
        if args.previous_plan and previous is None:
            raise ValueError('Previous plan must be a JSON object')
        errors = check_repository(args.root.resolve(), args.baseline, args.brownfield, previous, args.skill_dir)
    except (OSError, UnicodeError, ValueError) as exc:
        errors = [f'Cannot read repository: {exc}']
    if errors:
        print('\n'.join(f'ERROR: {e}' for e in errors))
        return 1
    print('PASS: structural repository, plan and task-record checks. Review/CI and correctness are not proven.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
