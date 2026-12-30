#!/usr/bin/env python3
"""Report what an older project must adopt to match the current skill. Read-only; changes nothing.

Usage: upgrade_project.py PROJECT_DIR
"""
import re
import sys
from pathlib import Path


def report(root):
    root = Path(root)
    log = root / 'docs/DECISIONS.md'
    if not log.is_file():
        return ['docs/DECISIONS.md is missing: this does not look like a project made with the skill']
    text = log.read_text(encoding='utf-8')
    todo = []
    if not re.search(r'^\s*Tier:\s*\S', text, re.M):
        todo.append('Add "Tier: <Light|Standard|High-assurance> (<who chose>)" to the status block. Propose a tier from the requirements and ask the owner (framework.md).')
    if not re.search(r'\bPhase:\s*\S', text):
        todo.append('Add "Phase: <discovery|requirements|design|build|verify|release|operate and maintain>" to the status block.')
    if not re.search(r'\bProfile:\s*\S', text):
        todo.append('Add the "Profile:" line (profile.md).')
    if not re.search(r'^\s*Security and privacy:\s*\S', text, re.M | re.I):
        todo.append('Add the "Security and privacy:" status line.')
    if not (root / 'docs/LEARNINGS.md').is_file():
        todo.append('Optional: add docs/LEARNINGS.md from the template for lessons learned.')
    if (root / 'docs/quality').is_dir() is False and re.search(r'^\s*Tier:\s*(standard|high)', text, re.M | re.I):
        todo.append('Quality artifacts (docs/quality/: test catalog, defect register, release report) arrive with the QA playbook; add them when QA next works on this project.')
    return todo or ['Nothing to adopt: the project matches the current skill.']


def main(argv):
    if len(argv) != 2:
        print(__doc__)
        return 2
    for line in report(argv[1]):
        print('-', line)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
