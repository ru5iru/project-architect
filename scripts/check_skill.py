#!/usr/bin/env python3
"""Check the distributable planning skill, not a generated project."""
import json
import re
import sys
from pathlib import Path
from check_repository import BROWNFIELD_REQUIRED, REQUIRED as GENERATED_REQUIRED, check_plan

ROOT = Path(__file__).resolve().parents[1]
ROLE_SKILLS = ('pa-business-analyst', 'pa-product-manager', 'pa-architect', 'pa-ux-designer',
               'pa-developer', 'pa-qa', 'pa-devops-security', 'pa-data-engineer', 'pa-tech-writer', 'pa-estimator')

REQUIRED = (
    'SKILL.md README.md LICENSE AGENTS.md CONTRIBUTING.md CHANGELOG.md SECURITY.md VERIFICATION.md '
    'references/discovery.md references/planning.md references/repository-contract.md '
    'references/engineering-policy.md references/evaluation.md references/brownfield-discovery.md '
    'references/repository-analysis.md references/brownfield-contract.md references/feature-planning.md references/modernization.md '
    'references/eval-cases.json scripts/eval_cases.py references/documentation-policy.md '
    'assets/templates/optional/DATA_MODEL.md assets/templates/optional/INTERFACE_CONTRACTS.md assets/templates/optional/SECURITY_PRIVACY.md '
    'assets/templates/optional/TEST_STRATEGY.md assets/templates/optional/RELEASE.md assets/templates/optional/THIRD_PARTY.md '
    'assets/templates/optional/CONTRIBUTING.md assets/templates/optional/CHANGELOG.md '
    'assets/templates/team/LEAD_SKILL.md assets/templates/team/REVIEW_SKILL.md docs/TEAM.md '
    'references/team/trial-log.md references/team/profile.md references/team/change-request.md references/team/baseline-review.md assets/templates/optional/USER_GUIDE.md references/team/ux-design.md assets/templates/optional/TRIAL_LOG.md references/team/protocol.md references/team/handoffs.md references/team/diagrams.md references/team/techniques.md assets/templates/optional/UX.md '
    + ' '.join(f'skills/{r}/SKILL.md' for r in ROLE_SKILLS) + ' '
    'assets/templates/AGENTS.md assets/templates/LEARNINGS.md assets/templates/TASK_SKILL.md assets/templates/TASK_RECORD.md '
    'assets/templates/ADR.md assets/templates/TASKS.example.json '
    'assets/templates/pull_request_template.md assets/templates/CURRENT_STATE.md assets/templates/GAP_ANALYSIS.md '
    'assets/templates/BASELINE_VERIFICATION.md assets/examples/TASK_RECORD.example.md '
    'scripts/check_repository.py scripts/test_checker.py scripts/check_skill.py scripts/test_check_skill.py scripts/check_doc_freshness.py scripts/test_check_doc_freshness.py scripts/analyze_trial.py scripts/test_analyze_trial.py scripts/check_contrast.py scripts/project_status.py scripts/test_project_status.py '
    'adapters/README.md adapters/codex.md adapters/claude-code.md adapters/chatgpt.md adapters/generic.md '
    'docs/INSTALLATION.md docs/USAGE.md docs/PROMPTS.md docs/ARCHITECTURE.md docs/TROUBLESHOOTING.md docs/COMPATIBILITY.md '
    'docs/GENERATED_REPOSITORY.md docs/PUBLISHING.md '
    'docs/MAINTENANCE.md docs/LICENSING.md docs/EXISTING_PROJECT_GUIDE.md docs/changes/README.md examples/README.md '
    '.github/workflows/ci.yml .github/pull_request_template.md .github/dependabot.yml '
    '.github/ISSUE_TEMPLATE/bug_report.md .github/ISSUE_TEMPLATE/feature_request.md '
    '.gitignore .editorconfig'
).split()

SKILL_NAME = 'project-architect'
FRONTMATTER_KEYS = {'name', 'description', 'license', 'compatibility', 'metadata', 'allowed-tools'}
NAME_RE = re.compile(r'[a-z0-9]+(?:-[a-z0-9]+)*')


# Generated-project files whose template has a different name, and files that are generated per stack.
TEMPLATE_NAMES = {
    'README.md': 'PROJECT_README.md',
    'SKILL.md': 'TASK_SKILL.md',
    'docs/TASKS.json': 'TASKS.example.json',
    'docs/templates/TASK_RECORD.md': 'TASK_RECORD.md',
    'docs/templates/ADR.md': 'ADR.md',
}
STACK_SPECIFIC = {'.gitignore', '.editorconfig'}


def missing_templates(root):
    """Return required generated files that have no template under assets/templates."""
    missing = []
    for path in GENERATED_REQUIRED + BROWNFIELD_REQUIRED:
        if path in STACK_SPECIFIC:
            continue
        name = TEMPLATE_NAMES.get(path, Path(path).name)
        if not (root / 'assets' / 'templates' / name).is_file():
            missing.append(f'{path} (expected assets/templates/{name})')
    return missing


def slugify(heading):
    """GitHub-style heading anchor: lowercase, punctuation dropped, spaces to hyphens."""
    heading = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', heading)
    heading = re.sub(r'[`*_~]', '', heading).strip().lower()
    return re.sub(r'[^\w\- ]', '', heading).replace(' ', '-')


def heading_anchors(text):
    """Return the set of anchors the headings of a Markdown document produce."""
    text = re.sub(r'```.*?```', '', text, flags=re.S)
    seen, anchors = {}, set()
    for match in re.finditer(r'^#{1,6}\s+(.+?)\s*#*\s*$', text, re.M):
        slug = slugify(match[1])
        count = seen.get(slug, 0)
        seen[slug] = count + 1
        anchors.add(slug if count == 0 else f'{slug}-{count}')
    return anchors


CASE_KEYS = ('id', 'title', 'mode', 'minTier', 'prompt', 'expect', 'failIf')


def check_eval_cases(root):
    """Validate references/eval-cases.json and that docs/COMPATIBILITY.md has a row for every case."""
    path = root / 'references' / 'eval-cases.json'
    if not path.is_file():
        return [f'Missing {path.relative_to(root)}']
    try:
        data = json.loads(path.read_text(encoding='utf-8'))
    except ValueError as exc:
        return [f'eval-cases.json is not valid JSON: {exc}']
    errors, seen = [], set()
    tiers = data.get('tiers') if isinstance(data, dict) else None
    cases = data.get('cases') if isinstance(data, dict) else None
    if not isinstance(tiers, list) or not isinstance(cases, list) or not cases:
        return ['eval-cases.json needs a tiers list and a non-empty cases list']
    for case in cases:
        cid = case.get('id') if isinstance(case, dict) else None
        if not isinstance(cid, str) or not re.fullmatch(r'E\d{2}', cid):
            errors.append(f'eval case has an invalid id: {cid!r}')
            continue
        if cid in seen:
            errors.append(f'eval case {cid} is duplicated')
        seen.add(cid)
        for key in CASE_KEYS:
            if key not in case:
                errors.append(f'eval case {cid} is missing {key}')
        if case.get('minTier') not in tiers:
            errors.append(f'eval case {cid} has an unknown minTier {case.get("minTier")!r}')
        for key in ('expect', 'failIf'):
            value = case.get(key)
            if not (isinstance(value, list) and value and all(isinstance(v, str) and v.strip() for v in value)):
                errors.append(f'eval case {cid}: {key} must be a non-empty list of strings')
    matrix = root / 'docs' / 'COMPATIBILITY.md'
    listed = set(re.findall(r'^\| (E\d{2}) \|', matrix.read_text(encoding='utf-8'), re.M)) if matrix.is_file() else set()
    errors += [f'docs/COMPATIBILITY.md has no row for eval case {cid}' for cid in sorted(seen - listed)]
    errors += [f'docs/COMPATIBILITY.md lists unknown eval case {cid}' for cid in sorted(listed - seen)]
    return errors


def _unquote(value):
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in '"\'':
        return value[1:-1]
    return value


def parse_frontmatter(text):
    """Parse the small YAML subset Agent Skills use: scalar keys plus a one-level metadata map."""
    if not text.startswith('---\n'):
        return None, ['SKILL.md must start with a --- front matter block']
    end = text.find('\n---\n', 4)
    if end == -1:
        return None, ['SKILL.md front matter is not closed with ---']
    data, errors, current = {}, [], None
    for line in text[4:end].splitlines():
        if not line.strip():
            continue
        if line.startswith((' ', '\t')):
            if current != 'metadata':
                errors.append(f'Unexpected indented line in front matter: {line.strip()}')
                continue
            key, sep, value = line.strip().partition(':')
            if not sep:
                errors.append(f'Invalid metadata line: {line.strip()}')
                continue
            data['metadata'][key.strip()] = _unquote(value)
            continue
        key, sep, value = line.partition(':')
        key = key.strip()
        if not sep or not key:
            errors.append(f'Invalid front matter line: {line}')
            current = None
            continue
        if key in data:
            errors.append(f'Duplicate front matter key: {key}')
        data[key] = {} if key == 'metadata' and not value.strip() else _unquote(value)
        current = key
    return data, errors


def check_frontmatter(text, expected_name=SKILL_NAME):
    """Validate against the Agent Skills specification limits."""
    data, errors = parse_frontmatter(text)
    if data is None:
        return None, errors
    for key in data:
        if key not in FRONTMATTER_KEYS:
            errors.append(f'Unknown front matter key: {key}')
    name, description = data.get('name', ''), data.get('description', '')
    if not name:
        errors.append('Missing name')
    elif len(name) > 64 or not NAME_RE.fullmatch(name):
        errors.append('name must be 1-64 lowercase letters, digits and single hyphens')
    elif name != expected_name:
        errors.append(f'name must be {expected_name}')
    if not isinstance(description, str) or not description.strip():
        errors.append('Missing description')
    elif len(description) > 1024:
        errors.append(f'description is {len(description)} characters; the limit is 1024')
    compat = data.get('compatibility')
    if compat is not None and not (isinstance(compat, str) and 1 <= len(compat) <= 500):
        errors.append('compatibility must be 1-500 characters')
    meta = data.get('metadata')
    if meta is not None and (not isinstance(meta, dict) or not all(isinstance(v, str) for v in meta.values())):
        errors.append('metadata must be a map of string values')
    return data, errors


def release_versions(root):
    """Return (latest dated CHANGELOG version, README version), either may be None."""
    changelog = (root / 'CHANGELOG.md').read_text(encoding='utf-8') if (root / 'CHANGELOG.md').is_file() else ''
    readme = (root / 'README.md').read_text(encoding='utf-8') if (root / 'README.md').is_file() else ''
    changed = re.search(r'^## (\d+\.\d+\.\d+) - \d{4}-\d{2}-\d{2}', changelog, re.M)
    shown = re.search(r'\*\*Version:\*\*\s*(\d+\.\d+\.\d+)', readme)
    return (changed[1] if changed else None), (shown[1] if shown else None)


def check_template_purposes(root):
    """Every template for a core or optional document must state when it is updated."""
    names = ['PROJECT_README.md', 'AGENTS.md', 'PROJECT_SPECIFICATION.md', 'ARCHITECTURE.md', 'DECISIONS.md', 'STARTER_VERIFICATION.md']
    paths = [root / 'assets/templates' / n for n in names] + sorted((root / 'assets/templates/optional').glob('*.md')) + sorted((root / 'assets/templates/team').glob('*.md'))
    return [f'{p.relative_to(root)}: add a purpose line and an "Update when:" line'
            for p in paths if p.is_file() and not re.search(r'^Update when:', p.read_text(encoding='utf-8'), re.M)]


def check_role_skills(root):
    """Each team role under skills/ is a valid Agent Skill whose name matches its folder."""
    errors = []
    for path in sorted((root / 'skills').glob('*/SKILL.md')):
        folder = path.parent.name
        data, problems = check_frontmatter(path.read_text(encoding='utf-8'), expected_name=folder)
        errors += [f'skills/{folder}/SKILL.md: {p}' for p in problems]
        if data and not folder.startswith('pa-'):
            errors.append(f'skills/{folder}: role skill names start with pa-')
        if len(path.read_text(encoding='utf-8').splitlines()) > 120:
            errors.append(f'skills/{folder}/SKILL.md: keep role skills under 120 lines; move detail to references/')
        text = path.read_text(encoding='utf-8')
        link = re.search(r'references/playbooks/([a-z-]+\.md)', text)
        if folder in ROLE_SKILLS and not link:
            errors.append(f'skills/{folder}/SKILL.md: must point to its playbook in references/playbooks/')
        elif link and not (root / 'references/playbooks' / link[1]).is_file():
            errors.append(f'skills/{folder}/SKILL.md: playbook {link[1]} does not exist')
    for playbook in sorted((root / 'references/playbooks').glob('*.md')) if (root / 'references/playbooks').is_dir() else []:
        if playbook.name == 'README.md':
            continue
        body = playbook.read_text(encoding='utf-8')
        practices = len(re.findall(r'^### ', body, re.M))
        if practices != len(re.findall(r'^Applies when:', body, re.M)):
            errors.append(f'references/playbooks/{playbook.name}: every practice (### heading) needs one "Applies when:" line')
        if len(body.splitlines()) > 250:
            errors.append(f'references/playbooks/{playbook.name}: keep playbooks under 250 lines')
    errors += [f'skills/{r}/SKILL.md is missing' for r in ROLE_SKILLS if not (root / 'skills' / r / 'SKILL.md').is_file()] if (root / 'skills').is_dir() else []
    return errors


def main():
    errors = [f'Missing/empty: {name}' for name in REQUIRED
              if not (ROOT / name).is_file() or not (ROOT / name).stat().st_size]
    errors += [f'No template for required generated file: {m}' for m in missing_templates(ROOT)]
    errors += check_eval_cases(ROOT)
    errors += check_template_purposes(ROOT)
    errors += check_role_skills(ROOT)
    skill = ROOT / 'SKILL.md'
    if skill.is_file():
        data, problems = check_frontmatter(skill.read_text(encoding='utf-8'))
        errors += [f'SKILL.md: {p}' for p in problems]
        if data:
            changelog_version, readme_version = release_versions(ROOT)
            version = data.get('metadata', {}).get('version')
            for label, other in (('CHANGELOG', changelog_version), ('README', readme_version)):
                if version and other and version != other:
                    errors.append(f'SKILL.md metadata.version {version} differs from {label} version {other}')
        if ROOT.name != SKILL_NAME:
            print(f'WARNING: directory is named {ROOT.name!r}; the specification expects it to match the skill name {SKILL_NAME!r}.',
                  file=sys.stderr)
    example = ROOT / 'assets/templates/TASKS.example.json'
    if example.is_file():
        try:
            errors.extend(check_plan(json.loads(example.read_text(encoding='utf-8')), baseline=True))
        except (ValueError, OSError) as exc:
            errors.append(f'Invalid sample plan: {exc}')
    anchor_cache = {}
    for path in ROOT.rglob('*.md'):
        if '.git' in path.parts or any(part.startswith('.') for part in path.relative_to(ROOT).parts[:-1]):
            continue
        # Templates intentionally refer to files that will exist in generated projects.
        if 'templates' in path.relative_to(ROOT).parts:
            continue
        content = re.sub(r'```.*?```', '', path.read_text(encoding='utf-8'), flags=re.S)
        for target in re.findall(r'\]\(([^\s)]+)\)', content):
            if '://' in target or target.startswith(('#', 'mailto:')) or '{{' in target:
                continue
            relative, _, fragment = target.partition('#')
            destination = path if not relative else path.parent / relative
            if not destination.exists():
                errors.append(f'{path.relative_to(ROOT)}: missing link {target}')
            elif fragment and destination.is_file() and destination.suffix == '.md':
                if destination not in anchor_cache:
                    anchor_cache[destination] = heading_anchors(destination.read_text(encoding='utf-8'))
                if fragment.lower() not in anchor_cache[destination]:
                    errors.append(f'{path.relative_to(ROOT)}: missing anchor {target}')
    if errors:
        print('\n'.join(f'ERROR: {e}' for e in errors))
        return 1
    print('PASS: skill manifest, required distribution files, template coverage, evaluation cases, example backlog, relative Markdown links and anchors.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
