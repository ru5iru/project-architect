import copy
import json
import tempfile
import unittest
from pathlib import Path
from check_repository import REQUIRED, HEADINGS, check_plan, check_record, check_repository


def fixture():
    # Self-contained so tests can be copied into any generated repository.
    def task(n, deps, reqs):
        return dict(id=f'APP-{n:03}', phase='0', title='Example', release='MVP', kind='setup',
                    dependsOn=deps, requirements=reqs, deliverable='Artifact',
                    acceptance=['Artifact exists'], verification=['Inspect artifact'], gate=None, status='TODO')
    return dict(project='Example', taskPrefix='APP', requirements=[dict(id='FR-001', description='A requirement', release='MVP')],
                tasks=[task(1, [], []), task(2, ['APP-001'], ['FR-001'])])


class CheckerTests(unittest.TestCase):
    def test_valid_baseline(self):
        self.assertEqual(check_plan(fixture(), True), [])

    def test_duplicate(self):
        plan = fixture(); plan['tasks'].append(copy.deepcopy(plan['tasks'][0]))
        self.assertTrue(any('Duplicate' in x for x in check_plan(plan)))

    def test_cycle_and_forward(self):
        plan = fixture(); plan['tasks'][0]['dependsOn'] = ['APP-002']
        self.assertTrue(any('prerequisite' in x for x in check_plan(plan)))

    def test_release_dependency(self):
        plan = fixture(); plan['tasks'][0]['release'] = 'LATER'
        self.assertTrue(any('MVP depends' in x for x in check_plan(plan)))

    def test_uncovered(self):
        plan = fixture(); plan['tasks'][1]['requirements'] = []
        self.assertTrue(any('Uncovered' in x for x in check_plan(plan)))

    def test_active(self):
        plan = fixture()
        for task in plan['tasks']: task['status'] = 'IN_PROGRESS'
        errors = check_plan(plan, True)
        self.assertTrue(any('More than one' in x for x in errors))
        self.assertTrue(any('baseline' in x for x in errors))
        self.assertTrue(any('not DONE' in x for x in errors))

    def test_record(self):
        record = 'Local acceptance: PASS\nIntegration gate: PENDING\n' + ''.join(f'\n## {h}\nActual evidence.\n' for h in HEADINGS)
        self.assertEqual(check_record(record, 'DONE'), [])
        self.assertTrue(check_record(record + '{{placeholder}}', 'DONE'))
        self.assertTrue(check_record(record.replace('Actual evidence.', ''), 'DONE'))
        self.assertTrue(check_record(record, 'BLOCKED'))

    def test_repo(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in REQUIRED:
                path = root / name; path.parent.mkdir(parents=True, exist_ok=True); path.write_text('Example', encoding='utf-8')
            skill = '---\nname: example-task\ndescription: Example skill.\n---\nInstructions.\n'
            (root / 'SKILL.md').write_text(skill, encoding='utf-8')
            path = root / '.agents/skills/example-task/SKILL.md'; path.parent.mkdir(parents=True); path.write_text(skill, encoding='utf-8')
            plan = fixture()
            (root / 'docs/TASKS.json').write_text(json.dumps(plan), encoding='utf-8')
            (root / 'docs/IMPLEMENTATION_ROADMAP.md').write_text('APP-001\nAPP-002', encoding='utf-8')
            self.assertEqual(check_repository(root, True), [])
            path.write_text('Wrong', encoding='utf-8')
            self.assertTrue(any('differs' in e for e in check_repository(root)))
            plan['tasks'][0]['status'] = 'DONE'
            (root / 'docs/TASKS.json').write_text(json.dumps(plan), encoding='utf-8')
            self.assertTrue(any('Missing record' in e for e in check_repository(root)))


if __name__ == '__main__':
    unittest.main(verbosity=2)
