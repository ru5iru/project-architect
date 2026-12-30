#!/usr/bin/env python3
"""Build the packet an independent QA reviewer reads: specification, the task's cases and the changed build files.

Excludes Developer notes (task records, learnings) so the reviewer works from the spec and the build alone.
Usage: qa_packet.py PROJECT_DIR TASK_ID [--out FILE]
"""
import json
import sys
from pathlib import Path


def build(root, task_id):
    root = Path(root)
    plan = json.loads((root / 'docs/TASKS.json').read_text(encoding='utf-8'))
    task = next((t for t in plan['tasks'] if t.get('id') == task_id), None)
    if not task:
        raise SystemExit(f'No task {task_id} in docs/TASKS.json')
    reqs = set(task.get('requirements', []))
    cases = []
    cat = root / 'docs/quality/test-cases.json'
    if cat.is_file():
        cases = [c for c in json.loads(cat.read_text(encoding='utf-8')).get('cases', []) if reqs & set(c.get('requirements', []))]
    spec = root / 'docs/PROJECT_SPECIFICATION.md'
    parts = [f'# QA packet for {task_id}: {task.get("title", "")}', '',
             'Read only this packet and the build. Do not read task records or the Developer\'s notes. Run the cases, then add exploratory and negative cases.', '',
             '## Task', json.dumps({k: task.get(k) for k in ('id', 'title', 'requirements', 'acceptance', 'files') if k in task}, indent=1), '',
             '## Specification', spec.read_text(encoding='utf-8') if spec.is_file() else 'missing', '',
             '## Cases for this task', json.dumps(cases, indent=1) if cases else 'none yet: design them from the requirements first', '',
             '## Build files']
    parts += [f'- {f}' for f in task.get('files', [])] or ['- (the task lists no files; use the repository diff)']
    return '\n'.join(parts) + '\n'


def main(argv):
    args = [a for a in argv[1:] if a != '--out']
    if len(args) < 2:
        print(__doc__)
        return 2
    text = build(args[0], args[1])
    if '--out' in argv:
        Path(argv[argv.index('--out') + 1]).write_text(text, encoding='utf-8')
    else:
        print(text)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
