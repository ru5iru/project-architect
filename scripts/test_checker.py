import copy
import json
import tempfile
import unittest
from pathlib import Path
from check_repository import REQUIRED, BROWNFIELD_REQUIRED, HEADINGS, check_plan, check_record, check_repository, check_revision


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


class BrownfieldTests(unittest.TestCase):
    def test_new_high_id_prerequisite(self):
        old = fixture(); plan = copy.deepcopy(old)
        task = copy.deepcopy(plan['tasks'][0]); task['id'] = 'APP-003'
        plan['tasks'].insert(1, task)
        plan['tasks'][2]['dependsOn'].append('APP-003')
        self.assertEqual(check_plan(plan, brownfield=True), [])
        self.assertEqual(check_revision(old, plan), [])
        self.assertTrue(check_plan(plan))

    def test_brownfield_cycle(self):
        plan = fixture(); plan['tasks'][0]['dependsOn'] = ['APP-002']
        self.assertTrue(any('prerequisite' in e for e in check_plan(plan, brownfield=True)))

    def test_duplicate_numeric_ids(self):
        plan = fixture(); task = copy.deepcopy(plan['tasks'][0]); task['id'] = 'APP-0001'
        plan['tasks'].append(task)
        self.assertTrue(any('duplicate numeric' in e for e in check_plan(plan, brownfield=True)))

    def test_history_unchanged(self):
        old = fixture(); old['tasks'][0]['status'] = 'DONE'; plan = copy.deepcopy(old)
        self.assertEqual(check_revision(old, plan), [])
        plan['tasks'][0]['title'] = 'Changed'
        self.assertTrue(any('non-TODO' in e for e in check_revision(old, plan)))
        plan = copy.deepcopy(old); plan['tasks'][0]['status'] = 'TODO'
        self.assertTrue(check_revision(old, plan))

    def test_active_preserved(self):
        old = fixture(); old['tasks'][0]['status'] = 'BLOCKED'; plan = copy.deepcopy(old)
        plan['tasks'][0]['status'] = 'TODO'
        self.assertTrue(any('non-TODO' in e for e in check_revision(old, plan)))

    def test_removed_id_and_reuse(self):
        old = fixture(); plan = copy.deepcopy(old)
        plan['tasks'][0]['id'] = 'APP-000'; plan['tasks'][1]['dependsOn'] = ['APP-000']
        errors = check_revision(old, plan)
        self.assertTrue(any('removed' in e for e in errors))
        self.assertTrue(any('previous maximum' in e for e in errors))

    def test_planning_cannot_finish_tasks(self):
        old = fixture(); plan = copy.deepcopy(old); plan['tasks'][0]['status'] = 'DONE'
        self.assertTrue(any('advance task status' in e for e in check_revision(old, plan)))
        plan = copy.deepcopy(old); task = copy.deepcopy(plan['tasks'][0]); task.update(id='APP-003', status='DONE')
        plan['tasks'].append(task)
        self.assertTrue(any('new task must start TODO' in e for e in check_revision(old, plan)))

    def test_supersede_and_replace(self):
        old = fixture(); plan = copy.deepcopy(old)
        replacement = copy.deepcopy(plan['tasks'][1]); replacement['id'] = 'APP-003'
        plan['tasks'][1].update(status='SUPERSEDED', supersededReason='Owner approved replacement')
        plan['tasks'].append(replacement)
        self.assertEqual(check_revision(old, plan), [])
        self.assertTrue(check_plan(plan))
        plan['tasks'][2]['dependsOn'] = ['APP-002']
        self.assertTrue(any('is SUPERSEDED' in e for e in check_plan(plan, brownfield=True)))

    def test_superseded_does_not_cover_mvp(self):
        plan = fixture(); plan['tasks'][1]['status'] = 'SUPERSEDED'
        errors = check_plan(plan, brownfield=True)
        self.assertTrue(any('supersession reason' in e for e in errors))
        self.assertTrue(any('Uncovered' in e for e in errors))

    def test_retire_requirement(self):
        old = fixture(); plan = copy.deepcopy(old)
        plan['requirements'][0]['retiredReason'] = 'Owner approved scope removal'
        self.assertTrue(any('live task maps' in e for e in check_plan(plan, brownfield=True)))
        plan['tasks'][1].update(status='SUPERSEDED', supersededReason='Requirement retired')
        self.assertEqual(check_revision(old, plan), [])
        self.assertTrue(check_plan(plan))

    def test_requirement_history(self):
        old = fixture(); plan = copy.deepcopy(old)
        plan['requirements'][0]['description'] = 'Different behavior'
        self.assertTrue(any('historical requirement changed' in e for e in check_revision(old, plan)))

    def test_adoption_document_contract(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in REQUIRED:
                path = root / name; path.parent.mkdir(parents=True, exist_ok=True); path.write_text('Example', encoding='utf-8')
            skill = '---\nname: example-task\ndescription: Example skill.\n---\nInstructions.\n'
            (root / 'SKILL.md').write_text(skill, encoding='utf-8')
            path = root / '.agents/skills/example-task/SKILL.md'; path.parent.mkdir(parents=True); path.write_text(skill, encoding='utf-8')
            (root / 'docs/TASKS.json').write_text(json.dumps(fixture()), encoding='utf-8')
            (root / 'docs/IMPLEMENTATION_ROADMAP.md').write_text('APP-001\nAPP-002', encoding='utf-8')
            self.assertEqual(check_repository(root, baseline=True), [])
            errors = check_repository(root, brownfield=True)
            self.assertEqual(len(errors), len(BROWNFIELD_REQUIRED))
            for name in BROWNFIELD_REQUIRED:
                (root / name).write_text('Observed baseline', encoding='utf-8')
            self.assertEqual(check_repository(root, brownfield=True, previous=fixture()), [])


class SkillDirTests(unittest.TestCase):
    def build(self, root, skill_dir):
        for name in REQUIRED:
            path = root / name; path.parent.mkdir(parents=True, exist_ok=True); path.write_text('Example', encoding='utf-8')
        skill = '---\nname: example-task\ndescription: Example skill.\n---\nInstructions.\n'
        (root / 'SKILL.md').write_text(skill, encoding='utf-8')
        copy = root / skill_dir / 'example-task' / 'SKILL.md'; copy.parent.mkdir(parents=True); copy.write_text(skill, encoding='utf-8')
        (root / 'docs/TASKS.json').write_text(json.dumps(fixture()), encoding='utf-8')
        (root / 'docs/IMPLEMENTATION_ROADMAP.md').write_text('APP-001\nAPP-002', encoding='utf-8')

    def test_custom_skill_dir(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); self.build(root, '.claude/skills')
            self.assertEqual(check_repository(root, True, skill_dir='.claude/skills'), [])
            self.assertTrue(any('missing or differs' in e for e in check_repository(root, True)))

    def test_skill_dir_must_stay_inside_repository(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); self.build(root, '.agents/skills')
            for bad in ('../outside', '/etc', '.'):
                self.assertTrue(any('--skill-dir' in e for e in check_repository(root, True, skill_dir=bad)), bad)


if __name__ == '__main__':
    unittest.main(verbosity=2)
