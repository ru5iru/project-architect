#!/usr/bin/env python3
"""Check the distributable planning skill, not a generated project."""
import json
import re
from pathlib import Path
from check_repository import check_plan

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = (
    'SKILL.md README.md LICENSE AGENTS.md CONTRIBUTING.md CHANGELOG.md SECURITY.md VERIFICATION.md '
    'references/discovery.md references/planning.md references/repository-contract.md '
    'references/engineering-policy.md references/evaluation.md references/brownfield-discovery.md '
    'references/repository-analysis.md references/brownfield-contract.md references/feature-planning.md references/modernization.md '
    'assets/templates/AGENTS.md assets/templates/TASK_SKILL.md assets/templates/TASK_RECORD.md '
    'assets/templates/ADR.md assets/templates/TASKS.example.json assets/templates/AGENT_START_PROMPT.md '
    'assets/templates/pull_request_template.md assets/templates/CURRENT_STATE.md assets/templates/GAP_ANALYSIS.md '
    'assets/templates/BASELINE_VERIFICATION.md scripts/check_repository.py scripts/test_checker.py '
    'docs/INSTALLATION.md docs/USAGE.md docs/GENERATED_REPOSITORY.md docs/PUBLISHING.md '
    'docs/MAINTENANCE.md docs/LICENSING.md docs/EXISTING_PROJECT_GUIDE.md docs/changes/README.md examples/README.md '
    '.github/workflows/ci.yml .github/pull_request_template.md .github/dependabot.yml '
    '.github/ISSUE_TEMPLATE/bug_report.md .github/ISSUE_TEMPLATE/feature_request.md '
    '.gitignore .editorconfig'
).split()


def main():
    errors = [f'Missing/empty: {name}' for name in REQUIRED
              if not (ROOT / name).is_file() or not (ROOT / name).stat().st_size]
    skill = ROOT / 'SKILL.md'
    if skill.is_file():
        if not re.match(r'\A---\nname: project-architect\ndescription: [^\n]+\n---\n', skill.read_text(encoding='utf-8')):
            errors.append('Invalid planning skill front matter')
    example = ROOT / 'assets/templates/TASKS.example.json'
    if example.is_file():
        try:
            errors.extend(check_plan(json.loads(example.read_text(encoding='utf-8')), baseline=True))
        except (ValueError, OSError) as exc:
            errors.append(f'Invalid sample plan: {exc}')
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
            relative = target.split('#', 1)[0]
            if relative and not (path.parent / relative).exists():
                errors.append(f'{path.relative_to(ROOT)}: missing link {target}')
    if errors:
        print('\n'.join(f'ERROR: {e}' for e in errors))
        return 1
    print('PASS: skill manifest, required distribution files, example backlog and relative Markdown links.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
