#!/usr/bin/env python3
"""Structural repository checks. No network, subprocess or file mutation."""
import argparse
import fnmatch
import json
import re
import sys
from pathlib import Path, PureWindowsPath

# The lean baseline. Everything else is optional and added on a trigger (see the documentation rules in AGENTS.md).
REQUIRED = ['README.md', 'AGENTS.md', 'SKILL.md', '.gitignore', '.editorconfig', 'docs/TASKS.json',
            'docs/PROJECT_SPECIFICATION.md', 'docs/ARCHITECTURE.md', 'docs/DECISIONS.md',
            'docs/templates/TASK_RECORD.md', 'docs/templates/ADR.md', 'docs/evidence/STARTER_VERIFICATION.md']
# Core documents that must open with a purpose and an "Update when:" line (warning, not error).
CORE_DOCS = ['docs/PROJECT_SPECIFICATION.md', 'docs/ARCHITECTURE.md', 'docs/DECISIONS.md', 'README.md', 'AGENTS.md',
             'docs/LEARNINGS.md']
RECORD_WORD_LIMIT = 700
# Advisory word budgets for a new project's documents (warnings only; not applied with --brownfield).
WORD_BUDGETS = {'README.md': 600, 'AGENTS.md': 700, 'docs/PROJECT_SPECIFICATION.md': 1000,
                'docs/ARCHITECTURE.md': 1200, 'docs/DECISIONS.md': 1200, 'docs/UX.md': 800,
                'docs/LEARNINGS.md': 400}
TOTAL_WORD_BUDGET = 7000
PLAN_WORDS_PER_TASK = 140
MAX_ACTIVE_LESSONS = 12
LESSON_ROW = re.compile(r'^\|\s*(L-\d+)\s*\|(.*)\|\s*$', re.M)
FENCED = re.compile(r'^```.*?^```', re.S | re.M)
LOCAL_PATH = re.compile(r'[A-Za-z]:\\(?:Users|Documents and Settings)\\|/(?:Users|home)/[A-Za-z0-9._-]+/')
LOG_HEADING = re.compile(r'^#{1,6}\s.*\b(interview (?:answers|state|log)|transcript|session log)\b', re.I | re.M)
BROWNFIELD_REQUIRED = [f'docs/{name}.md' for name in (
    'CURRENT_STATE', 'REPOSITORY_ANALYSIS', 'GAP_ANALYSIS', 'BASELINE_VERIFICATION')]
# Sections a record must also have when its task declares a `surface` (the vertical-slice schema).
SURFACE_HEADINGS = ['Exercised through', 'Stand-ins introduced', 'Documents affected']
# Every record needs these. Older, longer records are supersets and still pass.
HEADINGS = ['Objective and scope', 'Implementation', 'Verification', 'Handoff']
TOKEN = re.compile(r'\{\{[^\n]+?\}\}')
TOKEN_BLOCK = re.compile(r'^```tokens[ \t]*\n(.*?)^```', re.S | re.M)
HEX_COLOR = re.compile(r'#(?:[0-9A-Fa-f]{3}|[0-9A-Fa-f]{6})')
MIN_CONTRAST = {'text': 4.5, 'large': 3.0, 'ui': 3.0}


def luminance(color):
    color = color.lstrip('#')
    if len(color) == 3:
        color = ''.join(ch * 2 for ch in color)
    channels = []
    for i in (0, 2, 4):
        c = int(color[i:i + 2], 16) / 255
        channels.append(c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4)
    return 0.2126 * channels[0] + 0.7152 * channels[1] + 0.0722 * channels[2]


def contrast_ratio(a, b):
    high, low = sorted((luminance(a), luminance(b)), reverse=True)
    return (high + 0.05) / (low + 0.05)


def contrast_report(text):
    """Check the ```tokens block of docs/UX.md. Returns (rows, problems); rows are (fg, bg, kind, ratio, ok).

    Lines are `name: #hex` or `pair: <fg> on <bg>` with an optional ` large` or ` ui` suffix
    (3:1 instead of 4.5:1). Names may carry a prefix such as `dark.`."""
    block = TOKEN_BLOCK.search(text)
    if not block:
        return [], []
    colors, pairs, problems = {}, [], []
    for line in block[1].splitlines():
        line = line.split('#', 1)[0] if line.lstrip().startswith('#') else line
        match = re.match(r'^\s*([A-Za-z][\w.-]*)\s*:\s*(.+?)\s*$', line)
        if not match:
            continue
        key, value = match[1], match[2]
        if key == 'pair':
            pair = re.fullmatch(r'([\w.-]+) on ([\w.-]+)(?: (large|ui))?', value)
            if pair:
                pairs.append((pair[1], pair[2], pair[3] or 'text'))
            else:
                problems.append(f'unreadable pair "{value}" (use: pair: <foreground> on <background> [large|ui])')
        elif HEX_COLOR.fullmatch(value):
            colors[key] = value
    rows = []
    for fg, bg, kind in pairs:
        missing = [n for n in (fg, bg) if n not in colors]
        if missing:
            problems.append(f'pair "{fg} on {bg}" uses undefined color {missing[0]}')
            continue
        ratio = contrast_ratio(colors[fg], colors[bg])
        rows.append((fg, bg, kind, round(ratio, 2), ratio >= MIN_CONTRAST[kind]))
    return rows, problems



def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def string_list(value, required=False):
    return isinstance(value, list) and (not required or bool(value)) and all(nonempty(x) for x in value)


def paths_overlap(a, b):
    """Conservative overlap test for two `touches` entries (paths or globs)."""
    a, b = (re.sub(r'(/\*\*?|/)$', '', x.strip().lstrip('./')) for x in (a, b))
    if not a or not b:
        return True
    if fnmatch.fnmatch(a, b) or fnmatch.fnmatch(b, a):
        return True
    fixed = lambda x: re.split(r'[*?\[]', x)[0].rstrip('/')
    pa, pb = fixed(a), fixed(b)
    return pa == pb or pa.startswith(pb + '/') or pb.startswith(pa + '/') or not pa or not pb


def check_plan(plan, baseline=False, brownfield=False):
    errors = []
    if isinstance(plan, list):
        return ['Plan is an array, which is a legacy tracker shape. Keep it and add an adapter or a scoped '
                'backlog instead of converting it (owner approval is needed to change a tracker); '
                'this checker validates an object with project, taskPrefix, requirements and tasks']
    if not isinstance(plan, dict):
        return ['Plan must be an object']
    prefix = plan.get('taskPrefix')
    if not nonempty(plan.get('project')) or not isinstance(prefix, str) or not re.fullmatch(r'[A-Z]{2,8}', prefix):
        errors.append('Invalid project name or task prefix')
        prefix = 'INVALID'
    max_active = plan.get('maxActive', 1)
    if isinstance(max_active, bool) or not isinstance(max_active, int) or not 1 <= max_active <= 8:
        errors.append('maxActive must be an integer from 1 to 8 (default 1: one task at a time)')
        max_active = 1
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
    seen, covered, reachable = {}, set(), set()
    uses_surface = any(isinstance(t, dict) and 'surface' in t for t in tasks)
    active = 0
    running = []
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
        surface, wired_by = task.get('surface'), task.get('wiredBy')
        if 'surface' in task and not nonempty(surface):
            errors.append(f'{tid}: surface must be "internal" or the entry point a user or caller uses')
        elif baseline and task.get('kind') == 'feature' and 'surface' not in task:
            errors.append(f'{tid}: feature task needs a surface (the entry point where it can be exercised, or "internal")')
        internal = nonempty(surface) and surface.strip().lower() == 'internal'
        if internal and task.get('kind') == 'feature' and not nonempty(wired_by):
            errors.append(f'{tid}: internal feature task needs wiredBy (the task that makes it reachable)')
        if 'wiredBy' in task and (not internal or not nonempty(wired_by)):
            errors.append(f'{tid}: wiredBy applies only to internal tasks and must name a task ID')
        if status == 'SUPERSEDED' and not nonempty(task.get('supersededReason')):
            errors.append(f'{tid}: missing supersession reason')
        if 'supersededReason' in task and status != 'SUPERSEDED':
            errors.append(f'{tid}: unexpected supersession reason')
        if baseline and status != 'TODO':
            errors.append(f'{tid}: baseline must be TODO')
        if 'touches' in task and not string_list(task['touches'], required=True):
            errors.append(f'{tid}: touches must be a non-empty list of paths or globs')
        if status in ('IN_PROGRESS', 'BLOCKED'):
            active += 1
            running.append(task)
        for field in ('acceptance', 'verification'):
            if not string_list(task.get(field), required=True):
                errors.append(f'{tid}: missing {field}')
        if 'gate' not in task or (task['gate'] is not None and not nonempty(task['gate'])):
            errors.append(f'{tid}: invalid gate')
        if 'size' in task and task['size'] not in ('S', 'M', 'L'):
            errors.append(f'{tid}: size must be S, M or L')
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
                    if nonempty(surface) and not internal:
                        reachable.add(rid)
        seen[tid] = task
    for tid, task in seen.items():
        target = task.get('wiredBy')
        if nonempty(target):
            other = seen.get(target)
            if other is None or target == tid:
                errors.append(f'{tid}: wiredBy {target} is not another task in the plan')
            elif other.get('status') == 'SUPERSEDED' or (nonempty(other.get('surface')) and other['surface'].strip().lower() == 'internal') or 'surface' not in other:
                errors.append(f'{tid}: wiredBy {target} must be a live task with a user-facing surface')
    if active > max_active:
        errors.append('More than one active/blocked task' if max_active == 1 else f'More than {max_active} active/blocked tasks')
    if max_active > 1:
        for i, first in enumerate(running):
            for second in running[i + 1:]:
                a, b = first.get('touches'), second.get('touches')
                if not string_list(a, required=True) or not string_list(b, required=True):
                    errors.append(f'{first["id"]} and {second["id"]} run in parallel but need touches (the paths each may change)')
                elif any(paths_overlap(x, y) for x in a for y in b):
                    errors.append(f'{first["id"]} and {second["id"]} run in parallel but their touches overlap')
    for rid, req in reqs.items():
        if req['release'] == 'MVP' and 'retiredReason' not in req and rid not in covered:
            errors.append(f'Uncovered MVP requirement {rid}')
        elif uses_surface and req['release'] == 'MVP' and 'retiredReason' not in req and rid not in reachable:
            errors.append(f'MVP requirement {rid} has no task reachable through a real entry point (give one a user-facing surface)')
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


def check_record(content, status, task=None):
    errors = []
    headings = HEADINGS + (SURFACE_HEADINGS if isinstance(task, dict) and 'surface' in task else [])
    for heading in headings:
        if not re.search(r'^## ' + re.escape(heading) + r'\s*$', content, re.M):
            errors.append(f'Missing heading: {heading}')
    if status == 'DONE':
        if TOKEN.search(content):
            errors.append('Unresolved record placeholders')
        if not re.search(r'^Local acceptance: PASS\s*$', content, re.M):
            errors.append('DONE requires local PASS')
        gate = re.search(r'^Integration gate:(.*)$', content, re.M)
        if gate and gate[1].strip() not in ('PENDING', 'ACCEPTED'):
            errors.append('Invalid integration gate (omit the line; the pull request and merge commit are the evidence)')
        for heading in headings:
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
    windows_path = PureWindowsPath(str(skill_dir))
    if (skill_path.is_absolute() or skill_path.anchor or windows_path.anchor or '..' in skill_path.parts
            or '..' in windows_path.parts or not skill_path.parts):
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
    for role in ('lead', 'review'):
        for candidate in sorted((root / skill_path).glob(f'*-{role}/SKILL.md')):
            text = candidate.read_text(encoding='utf-8')
            head = re.match(r'---\nname: ([a-z0-9]+(?:-[a-z0-9]+)*)\n', text)
            if not head or head[1] != candidate.parent.name or not re.search(r'^description: .+', text, re.M):
                errors.append(f'Invalid team skill manifest: {candidate.relative_to(root).as_posix()} (name must match its folder)')
            elif TOKEN.search(text):
                errors.append(f'Unresolved template token in {candidate.relative_to(root).as_posix()}')
    try:
        plan = json.loads((root / 'docs/TASKS.json').read_text(encoding='utf-8'))
    except (OSError, ValueError) as exc:
        return errors + [f'Cannot load plan: {exc}']
    errors += check_plan(plan, baseline, brownfield)
    if previous is not None:
        errors += check_revision(previous, plan)
    if not isinstance(plan, dict) or not isinstance(plan.get('tasks'), list):
        return errors
    roadmap = root / 'docs/IMPLEMENTATION_ROADMAP.md'  # optional; when present it must list every task
    roadmap_text = roadmap.read_text(encoding='utf-8') if roadmap.is_file() else None
    for task in plan['tasks']:
        if not isinstance(task, dict) or not isinstance(task.get('id'), str) or not re.fullmatch(r'[A-Z]{2,8}-\d{3,}', task['id']):
            continue
        tid = task['id']
        if roadmap_text is not None and not re.search(r'(?<![\w-])' + re.escape(tid) + r'(?![\w-])', roadmap_text):
            errors.append(f'{tid} missing from roadmap')
        if task.get('status') in ('IN_PROGRESS', 'BLOCKED', 'DONE'):
            record = root / 'docs/evidence' / f'{tid}.md'
            if not record.is_file():
                errors.append(f'Missing record {tid}')
            else:
                errors += [f'{tid}: {e}' for e in check_record(record.read_text(encoding='utf-8'), task['status'], task)]
    return errors


def cross_reference_warnings(root, plan):
    """Requirement and decision IDs used in the design documents must exist."""
    warnings = []
    reqs = {r['id'] for r in plan.get('requirements', []) if isinstance(r, dict) and isinstance(r.get('id'), str)}
    prefixes = {rid.rsplit('-', 1)[0] for rid in reqs if '-' in rid} - {plan.get('taskPrefix')}
    log = root / 'docs/DECISIONS.md'
    known = set(re.findall(r'\bD-\d+\b', log.read_text(encoding='utf-8'))) if log.is_file() else set()
    for name in ('docs/PROJECT_SPECIFICATION.md', 'docs/ARCHITECTURE.md', 'docs/UX.md', 'docs/DATA_MODEL.md', 'README.md', 'AGENTS.md'):
        path = root / name
        if not path.is_file():
            continue
        text = FENCED.sub(' ', path.read_text(encoding='utf-8'))
        if prefixes:
            used = set(re.findall(r'\b(?:' + '|'.join(re.escape(p) for p in prefixes) + r')-\d{3}\b', text))
            missing = sorted(used - reqs)
            if missing:
                warnings.append(f'{name}: names {missing[0]}' + (f' and {len(missing) - 1} more' if len(missing) > 1 else '') + ' that docs/TASKS.json does not list as a requirement')
        if known:
            missing = sorted(set(re.findall(r'\bD-\d+\b', text)) - known)
            if missing:
                warnings.append(f'{name}: names {missing[0]}' + (f' and {len(missing) - 1} more' if len(missing) > 1 else '') + ' that docs/DECISIONS.md does not contain')
    return warnings


def check_warnings(root, plan=None, budgets=True):
    """Advisory findings about documentation bulk. They never fail the check."""
    warnings = []
    for name in CORE_DOCS:
        path = root / name
        if path.is_file() and not re.search(r'^\s*(?:>\s*)?Update when:', path.read_text(encoding='utf-8'), re.M):
            warnings.append(f'{name}: add a purpose line and an "Update when:" line (see AGENTS.md)')
    docs_total = 0
    for name in sorted(set(CORE_DOCS) | set(WORD_BUDGETS) | {'docs/THIRD_PARTY.md', 'docs/DATA_MODEL.md', 'docs/INTERFACE_CONTRACTS.md'}):
        path = root / name
        if not path.is_file():
            continue
        text = path.read_text(encoding='utf-8')
        words = len(FENCED.sub(' ', text).split())  # diagrams and wireframes in code fences are not prose
        docs_total += words
        if budgets and name in WORD_BUDGETS and words > WORD_BUDGETS[name]:
            warnings.append(f'{name}: {words} words, budget {WORD_BUDGETS[name]}. Cut repeated facts and detail that tests or code will hold, or split by reader need')
        if LOCAL_PATH.search(text):
            warnings.append(f'{name}: contains an absolute local path; use paths relative to the repository')
        if budgets and name == 'docs/DECISIONS.md' and not re.search(r'^\s*Security and privacy:\s*\S', text, re.M | re.I):
            warnings.append('docs/DECISIONS.md: add a "Security and privacy:" line to the status block (raised, or not needed and why)')
        if name in ('docs/DECISIONS.md', 'docs/PROJECT_SPECIFICATION.md') and LOG_HEADING.search(text):
            warnings.append(f'{name}: has an interview or session log section; record decisions, not the conversation')
    ignore = root / '.gitignore'
    if (root / 'trial-log').is_dir() or (ignore.is_file() and re.search(r'^/?trial-log', ignore.read_text(encoding='utf-8', errors='replace'), re.M)):
        if ignore.is_file() and re.search(r'^/?trial-log/?\s*$', ignore.read_text(encoding='utf-8', errors='replace'), re.M):
            warnings.append('.gitignore excludes trial-log/: the journal is the trial evidence and must travel with the project unless the owner asked otherwise')
    if budgets and (root / 'docs/DECISIONS.md').is_file() and not re.search(r'\bProfile:\s*\S', (root / 'docs/DECISIONS.md').read_text(encoding='utf-8')):
        warnings.append('docs/DECISIONS.md: add a "Profile:" line to the status block (greenfield or existing, UI, data, users, runs)')
    if budgets and (root / 'docs/DECISIONS.md').is_file():
        log_text = (root / 'docs/DECISIONS.md').read_text(encoding='utf-8')
        tier = re.search(r'^\s*Tier:\s*(\S[^\n]*)$', log_text, re.M)
        if not tier:
            warnings.append('docs/DECISIONS.md: add a "Tier:" line to the status block (Light, Standard or High-assurance, who chose it)')
        elif not re.match(r'(light|standard|high-assurance)\b', tier[1].strip(), re.I):
            warnings.append('docs/DECISIONS.md: Tier must start with Light, Standard or High-assurance')
        phase = re.search(r'\bPhase:\s*([A-Za-z ]+?)[.\n]', log_text)
        if phase and not re.fullmatch(r'(discovery|requirements|design|build|verify|release|operate( and maintain)?)', phase[1].strip(), re.I):
            warnings.append('docs/DECISIONS.md: Phase must be discovery, requirements, design, build, verify, release or operate and maintain')
    if isinstance(plan, dict) and isinstance(plan.get('tasks'), list):
        large = [t['id'] for t in plan['tasks'] if isinstance(t, dict) and t.get('size') == 'L' and t.get('status') in ('TODO', 'BLOCKED') and isinstance(t.get('id'), str)]
        if large:
            warnings.append(f'Large tasks ({", ".join(large[:5])}): split into S and M tasks or add a spike first')
        warnings += cross_reference_warnings(root, plan)
    if (root / 'docs/quality').is_dir():
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        try:
            from check_quality import check as quality_check
        except ImportError:
            warnings.append('docs/quality exists but check_quality.py is not next to this checker; copy it to validate the test catalog')
        else:
            _, q_errors, q_warnings, _, _ = quality_check(root)
            warnings += [f'docs/quality: {m}' for m in q_errors + q_warnings]
    elif budgets and (root / 'docs/DECISIONS.md').is_file():
        log_text = (root / 'docs/DECISIONS.md').read_text(encoding='utf-8')
        tier = re.search(r'^\s*Tier:\s*(standard|high)', log_text, re.M | re.I)
        phase = re.search(r'\bPhase:\s*(verify|release|operate)', log_text, re.I)
        if tier and phase:
            warnings.append('Tier is Standard or High-assurance and the phase is verify or later, but docs/quality/ does not exist: add the test catalog, defect register and release report (QA playbook)')
    ux = root / 'docs/UX.md'
    if ux.is_file():
        rows, problems = contrast_report(ux.read_text(encoding='utf-8'))
        warnings += [f'docs/UX.md tokens: {p}' for p in problems]
        warnings += [f'docs/UX.md: {fg} on {bg} is {ratio}:1, below {MIN_CONTRAST[kind]}:1 for {kind}; adjust a value and ask the owner'
                     for fg, bg, kind, ratio, ok in rows if not ok]
    plan_file = root / 'docs/TASKS.json'
    if budgets and isinstance(plan, dict) and isinstance(plan.get('tasks'), list) and plan['tasks'] and plan_file.is_file():
        per_task = len(plan_file.read_text(encoding='utf-8').split()) // len(plan['tasks'])
        if per_task > PLAN_WORDS_PER_TASK:
            warnings.append(f'docs/TASKS.json averages {per_task} words per task, budget {PLAN_WORDS_PER_TASK}. Keep acceptance and verification to what a check can prove; detail belongs in the task record')
    if budgets and docs_total > TOTAL_WORD_BUDGET:
        warnings.append(f'Core documents total {docs_total} words, budget {TOTAL_WORD_BUDGET}')
    learnings = root / 'docs/LEARNINGS.md'
    lesson_ids = set()
    if not learnings.is_file():
        warnings.append('docs/LEARNINGS.md is missing: copy the template so the task skill can record lessons (projects made before it existed still pass)')
    if learnings.is_file():
        rows = LESSON_ROW.findall(learnings.read_text(encoding='utf-8'))
        ids = [rid for rid, _ in rows if 'LESSON_OR_DELETE' not in _]
        lesson_ids = set(ids)
        if len(ids) != len(lesson_ids):
            warnings.append('docs/LEARNINGS.md: duplicate lesson IDs')
        active = [rid for rid, rest in rows if rest.split('|')[-1].strip().lower().startswith('active') and 'LESSON_OR_DELETE' not in rest]
        if budgets and len(active) > MAX_ACTIVE_LESSONS:
            warnings.append(f'docs/LEARNINGS.md: {len(active)} active lessons, at most {MAX_ACTIVE_LESSONS}; promote them to AGENTS.md or the design documents, or retire stale ones')
    evidence = root / 'docs/evidence'
    if evidence.is_dir():
        for record in sorted(evidence.glob('*-[0-9][0-9][0-9]*.md')):
            record_text = record.read_text(encoding='utf-8')
            words = len(record_text.split())
            if words > RECORD_WORD_LIMIT:
                warnings.append(f'{record.name}: {words} words; task records should be short (about {RECORD_WORD_LIMIT} at most)')
            if budgets and re.search(r'^Local acceptance:\s*(PASS|FAIL)', record_text, re.M):
                note = re.search(r'^Learnings:\s*(.+)$', record_text, re.M)
                if not note:
                    warnings.append(f'{record.name}: add a "Learnings:" line to the handoff (a lesson id, or none)')
                else:
                    for lid in re.findall(r'\bL-\d+\b', note[1]):
                        if learnings.is_file() and lid not in lesson_ids:
                            warnings.append(f'{record.name}: names {lid}, which docs/LEARNINGS.md does not contain')
    tasks = plan.get('tasks') if isinstance(plan, dict) else None
    if isinstance(tasks, list) and tasks:
        docs = [t for t in tasks if isinstance(t, dict) and t.get('kind') == 'docs']
        if len(docs) * 10 > len(tasks) * 2 and len(docs) > 2:
            warnings.append(f'{len(docs)} of {len(tasks)} tasks are docs tasks; write documents inside the task that makes them true')
    if isinstance(plan, dict) and isinstance(plan.get('maxActive'), int) and plan['maxActive'] > 1 and isinstance(tasks, list):
        bare = [t['id'] for t in tasks if isinstance(t, dict) and t.get('status') == 'TODO' and 'touches' not in t and isinstance(t.get('id'), str)]
        if bare:
            warnings.append(f'maxActive is {plan["maxActive"]}; {len(bare)} TODO tasks have no touches and cannot run in parallel (first: {bare[0]})')
    return warnings


REPLAN_HINT = ('If this plan was replanned (IDs out of order, requirements retired, tasks superseded), '
               're-run with --brownfield, which keeps history intact.')
REPLAN_MARKERS = ('IDs must be numerically ordered', 'invalid retirement reason', 'invalid status')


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
    warnings = []
    if not errors:
        try:
            warnings = check_warnings(args.root.resolve(), json.loads((args.root / 'docs/TASKS.json').read_text(encoding='utf-8')), budgets=not args.brownfield)
        except (OSError, ValueError):
            pass
    if warnings:
        print('\n'.join(f'WARN: {w}' for w in warnings))
    if errors:
        print('\n'.join(f'ERROR: {e}' for e in errors))
        if not args.brownfield and any(m in e for e in errors for m in REPLAN_MARKERS):
            print(f'HINT: {REPLAN_HINT}')
        return 1
    print('PASS: structural repository, plan and task-record checks. Review/CI and correctness are not proven.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
