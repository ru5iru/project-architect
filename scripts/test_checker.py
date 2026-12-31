import copy
import json
import tempfile
import unittest
from pathlib import Path
from check_repository import REQUIRED, BROWNFIELD_REQUIRED, HEADINGS, SURFACE_HEADINGS, check_plan, check_record, check_repository, check_revision, check_warnings
import check_repository as cr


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
            for bad in ('../outside', '/etc', '.', 'C:outside', r'C:\outside', r'\outside', r'..\outside'):
                self.assertTrue(any('--skill-dir' in e for e in check_repository(root, True, skill_dir=bad)), bad)


def sliced():
    """A plan in the vertical-slice schema: an internal module wired by a user-facing task."""
    plan = fixture()
    plan['tasks'][1].update(kind='feature', surface='internal', wiredBy='APP-003', requirements=['FR-001'])
    plan['tasks'].append(dict(id='APP-003', phase='1', title='Expose it', release='MVP', kind='feature',
                              dependsOn=['APP-002'], requirements=['FR-001'], deliverable='Command',
                              acceptance=['Command prints the result'], verification=['Run the command'],
                              gate=None, status='TODO', surface='CLI: app FILE'))
    return plan


class VerticalSliceTests(unittest.TestCase):
    def test_valid_slice_plan(self):
        self.assertEqual(check_plan(sliced(), True), [])

    def test_baseline_feature_needs_surface(self):
        plan = sliced(); del plan['tasks'][2]['surface']
        self.assertTrue(any('needs a surface' in e for e in check_plan(plan, True)))
        self.assertFalse(any('needs a surface' in e for e in check_plan(plan)))  # required for new projects only

    def test_requirement_covered_only_by_internal_tasks(self):
        plan = sliced(); plan['tasks'][2]['requirements'] = []
        self.assertTrue(any('no task reachable' in e for e in check_plan(plan, True)))

    def test_internal_feature_needs_wired_by(self):
        plan = sliced(); del plan['tasks'][1]['wiredBy']
        self.assertTrue(any('needs wiredBy' in e for e in check_plan(plan, True)))

    def test_wired_by_must_name_a_user_facing_task(self):
        for target in ('APP-999', 'APP-002', 'APP-001'):
            plan = sliced(); plan['tasks'][1]['wiredBy'] = target
            self.assertTrue(any('wiredBy' in e for e in check_plan(plan, True)), target)

    def test_wired_by_only_on_internal_tasks(self):
        plan = sliced(); plan['tasks'][2]['wiredBy'] = 'APP-002'
        self.assertTrue(any('wiredBy applies only' in e for e in check_plan(plan, True)))

    def test_blank_surface_rejected(self):
        plan = sliced(); plan['tasks'][2]['surface'] = ' '
        self.assertTrue(any('surface must be' in e for e in check_plan(plan, True)))

    def test_legacy_plans_without_surface_still_pass(self):
        self.assertEqual(check_plan(fixture(), True), [])

    def test_array_plan_gets_a_specific_message(self):
        errors = check_plan([dict(id='X-001')])
        self.assertEqual(len(errors), 1)
        self.assertIn('legacy tracker', errors[0])


class RecordSectionTests(unittest.TestCase):
    def record(self, headings, gate='Integration gate: PENDING\n'):
        return 'Local acceptance: PASS\n' + gate + ''.join(f'\n## {h}\nActual evidence.\n' for h in headings)

    def test_surface_task_needs_new_sections(self):
        task = dict(surface='CLI: app FILE')
        self.assertTrue(any('Exercised through' in e for e in check_record(self.record(HEADINGS), 'DONE', task)))
        self.assertEqual(check_record(self.record(HEADINGS + SURFACE_HEADINGS), 'DONE', task), [])

    def test_old_records_still_pass_without_surface(self):
        self.assertEqual(check_record(self.record(HEADINGS), 'DONE', dict(kind='feature')), [])

    def test_empty_exercised_section_fails(self):
        text = self.record(HEADINGS + SURFACE_HEADINGS).replace('## Exercised through\nActual evidence.', '## Exercised through\n')
        self.assertTrue(any('Empty heading: Exercised through' in e for e in check_record(text, 'DONE', dict(surface='internal'))))

    def test_integration_gate_is_optional_but_validated(self):
        self.assertEqual(check_record(self.record(HEADINGS, gate=''), 'DONE'), [])
        self.assertTrue(check_record(self.record(HEADINGS, gate='Integration gate: MAYBE\n'), 'DONE'))


class LeanDocumentationTests(unittest.TestCase):
    LEGACY = ('Best practices followed', 'Design patterns and principles', 'Errors and vulnerabilities',
              'Transferable learning', 'Risks and follow-ups')

    def test_baseline_is_small(self):
        self.assertLessEqual(len(REQUIRED), 12)
        for name in ('docs/IMPLEMENTATION_ROADMAP.md', 'docs/DATA_MODEL.md', 'CONTRIBUTING.md', 'docs/GIT_WORKFLOW.md'):
            self.assertNotIn(name, REQUIRED)

    def test_short_record_passes_and_long_legacy_record_still_passes(self):
        def record(headings):
            body = ''.join(f'## {h}\nActual evidence.\n\n' for h in headings)
            return '# X\n\nLocal acceptance: PASS\n\n' + body
        self.assertEqual(check_record(record(HEADINGS), 'DONE'), [])
        self.assertEqual(check_record(record(HEADINGS + list(self.LEGACY)), 'DONE'), [])

    def test_roadmap_is_optional_but_checked_when_present(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in REQUIRED:
                path = root / name; path.parent.mkdir(parents=True, exist_ok=True); path.write_text('Example', encoding='utf-8')
            skill = '---\nname: example-task\ndescription: Example skill.\n---\nInstructions.\n'
            (root / 'SKILL.md').write_text(skill, encoding='utf-8')
            copy_ = root / '.agents/skills/example-task/SKILL.md'; copy_.parent.mkdir(parents=True); copy_.write_text(skill, encoding='utf-8')
            (root / 'docs/TASKS.json').write_text(json.dumps(fixture()), encoding='utf-8')
            self.assertEqual(check_repository(root, True), [])
            (root / 'docs/IMPLEMENTATION_ROADMAP.md').write_text('APP-001', encoding='utf-8')
            self.assertTrue(any('APP-002 missing from roadmap' in e for e in check_repository(root, True)))

    def test_warnings_for_missing_update_line_long_records_and_docs_tasks(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'docs/evidence').mkdir(parents=True)
            (root / 'README.md').write_text('# X\n\nNo trigger line.\n', encoding='utf-8')
            (root / 'docs/ARCHITECTURE.md').write_text('# A\n\nUpdate when: a boundary changes.\n', encoding='utf-8')
            (root / 'docs/evidence/APP-001.md').write_text('word ' * (cr.RECORD_WORD_LIMIT + 1), encoding='utf-8')
            plan = fixture()
            for task in plan['tasks']:
                task['kind'] = 'docs'
            plan['tasks'] += [copy.deepcopy(plan['tasks'][0]) for _ in range(2)]
            found = check_warnings(root, plan)
            self.assertTrue(any(w.startswith('README.md') for w in found))
            self.assertFalse(any(w.startswith('docs/ARCHITECTURE.md') for w in found))
            self.assertTrue(any('APP-001.md' in w for w in found))
            self.assertTrue(any('docs tasks' in w for w in found))

    def test_replanned_plan_gets_brownfield_hint(self):
        plan = fixture(); plan['tasks'][0]['id'], plan['tasks'][1]['id'] = 'APP-002', 'APP-001'
        plan['tasks'][1]['dependsOn'] = []; plan['tasks'][0]['dependsOn'] = []
        errors = check_plan(plan)
        self.assertTrue(any(m in e for e in errors for m in cr.REPLAN_MARKERS))
        self.assertEqual(check_plan(plan, brownfield=True), [])


class ParallelTests(unittest.TestCase):
    def plan(self, max_active=2):
        plan = fixture(); plan['maxActive'] = max_active
        extra = copy.deepcopy(plan['tasks'][0]); extra['id'] = 'APP-003'; plan['tasks'].append(extra)
        plan['tasks'][0]['status'] = 'IN_PROGRESS'; extra['status'] = 'IN_PROGRESS'
        return plan

    def test_default_allows_one_active_task(self):
        plan = self.plan(max_active=1)
        self.assertTrue(any('More than one active' in e for e in check_plan(plan)))
        del plan['maxActive']
        self.assertTrue(any('More than one active' in e for e in check_plan(plan)))

    def test_parallel_needs_disjoint_touches(self):
        plan = self.plan()
        self.assertTrue(any('need touches' in e for e in check_plan(plan)))
        plan['tasks'][0]['touches'] = ['src/parser/**']; plan['tasks'][2]['touches'] = ['src/parser/rules.py']
        self.assertTrue(any('overlap' in e for e in check_plan(plan)))
        plan['tasks'][2]['touches'] = ['src/reporter/**', 'tests/reporter/']
        self.assertEqual(check_plan(plan), [])

    def test_too_many_active_and_bad_values(self):
        plan = self.plan(max_active=1)
        plan['maxActive'] = 0
        self.assertTrue(any('maxActive' in e for e in check_plan(plan)))
        plan = fixture(); plan['tasks'][0]['touches'] = []
        self.assertTrue(any('touches must be' in e for e in check_plan(plan)))

    def test_overlap_helper(self):
        self.assertTrue(cr.paths_overlap('src/', 'src/a.py'))
        self.assertTrue(cr.paths_overlap('src/*.py', 'src/a.py'))
        self.assertFalse(cr.paths_overlap('src/a/**', 'src/b/**'))
        self.assertTrue(cr.paths_overlap('**', 'src/b'))

    def test_warns_when_parallel_plan_tasks_lack_touches(self):
        with tempfile.TemporaryDirectory() as tmp:
            plan = fixture(); plan['maxActive'] = 2
            self.assertTrue(any('no touches' in w for w in check_warnings(Path(tmp), plan)))


class TeamSkillTests(unittest.TestCase):
    def repo(self, root):
        for name in REQUIRED:
            path = root / name; path.parent.mkdir(parents=True, exist_ok=True); path.write_text('Example', encoding='utf-8')
        skill = '---\nname: example-task\ndescription: Example skill.\n---\nInstructions.\n'
        (root / 'SKILL.md').write_text(skill, encoding='utf-8')
        copy_ = root / '.agents/skills/example-task/SKILL.md'; copy_.parent.mkdir(parents=True); copy_.write_text(skill, encoding='utf-8')
        (root / 'docs/TASKS.json').write_text(json.dumps(fixture()), encoding='utf-8')

    def test_team_skills_are_validated_when_present(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); self.repo(root)
            lead = root / '.agents/skills/example-lead/SKILL.md'; lead.parent.mkdir(parents=True)
            lead.write_text('---\nname: example-lead\ndescription: Coordinates.\n---\nBody\n', encoding='utf-8')
            self.assertEqual(check_repository(root, True), [])
            lead.write_text('---\nname: wrong-name\ndescription: Coordinates.\n---\nBody\n', encoding='utf-8')
            self.assertTrue(any('Invalid team skill manifest' in e for e in check_repository(root, True)))
            lead.write_text('---\nname: example-lead\ndescription: {{WHAT}}\n---\nBody\n', encoding='utf-8')
            self.assertTrue(any('Unresolved template token' in e for e in check_repository(root, True)))


class DocumentBulkWarningTests(unittest.TestCase):
    def write(self, root, name, text):
        path = root / name; path.parent.mkdir(parents=True, exist_ok=True); path.write_text(text, encoding='utf-8')

    def test_budget_path_and_log_warnings(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.write(root, 'docs/DECISIONS.md', 'Update when: x\n\n## Interview answers\nSaved in C:\\Users\\someone\\project\n' + 'word ' * 1300)
            found = check_warnings(root, fixture())
            self.assertTrue(any('docs/DECISIONS.md: 13' in w and 'budget 1200' in w for w in found))
            self.assertTrue(any('absolute local path' in w for w in found))
            self.assertTrue(any('interview or session log' in w for w in found))
            self.assertFalse(any('budget' in w for w in check_warnings(root, fixture(), budgets=False)))

    def test_fenced_diagrams_do_not_count_toward_budgets(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.write(root, 'docs/UX.md', 'Update when: x\n\n```text\n' + 'box ' * 2000 + '\n```\nShort prose.\n')
            self.assertFalse(any('docs/UX.md' in w and 'budget' in w for w in check_warnings(root, fixture())))

    def test_total_budget(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in ('README.md', 'AGENTS.md', 'docs/ARCHITECTURE.md', 'docs/DATA_MODEL.md', 'docs/INTERFACE_CONTRACTS.md', 'docs/THIRD_PARTY.md'):
                self.write(root, name, 'Update when: x\n' + 'word ' * 1300)
            self.assertTrue(any('Core documents total' in w for w in check_warnings(root, fixture())))

    def test_security_line_and_plan_size(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.write(root, 'docs/DECISIONS.md', 'Update when: x\n\n## Status\nMode: greenfield.\n')
            self.assertTrue(any('Security and privacy' in w for w in check_warnings(root, fixture())))
            self.assertFalse(any('Security and privacy' in w for w in check_warnings(root, fixture(), budgets=False)))
            self.write(root, 'docs/DECISIONS.md', 'Update when: x\n\n## Status\nSecurity and privacy: not needed, own local data.\n')
            self.assertFalse(any('Security and privacy' in w for w in check_warnings(root, fixture())))
            plan = fixture()
            plan['tasks'][0]['deliverable'] = 'word ' * 400
            self.write(root, 'docs/TASKS.json', json.dumps(plan))
            self.assertTrue(any('words per task' in w for w in check_warnings(root, plan)))
            self.assertFalse(any('words per task' in w for w in check_warnings(root, fixture(), budgets=False)))

    def test_learnings_rules(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            rows = ''.join(f'| L-{i:03d} | lesson | all | APP-001 | active |\n' for i in range(1, 14))
            self.write(root, 'docs/LEARNINGS.md', 'Update when: x\n\n| ID | Lesson | Applies to | Source | State |\n|---|---|---|---|---|\n' + rows)
            found = check_warnings(root, fixture())
            self.assertTrue(any('13 active lessons' in w for w in found), found)
            self.write(root, 'docs/LEARNINGS.md', 'Update when: x\n\n| ID | Lesson | Applies to | Source | State |\n|---|---|---|---|---|\n| L-001 | a | all | APP-001 | active |\n| L-001 | b | all | APP-002 | promoted |\n')
            self.assertTrue(any('duplicate lesson IDs' in w for w in check_warnings(root, fixture())))
            self.write(root, 'docs/evidence/APP-001.md', '# APP-001\n\nLocal acceptance: PASS\n\n## Handoff\nDone.\n')
            self.assertTrue(any('Learnings:' in w for w in check_warnings(root, fixture())))
            self.write(root, 'docs/evidence/APP-001.md', '# APP-001\n\nLocal acceptance: PASS\n\n## Handoff\nDone.\nLearnings: L-009\n')
            self.assertTrue(any('L-009' in w for w in check_warnings(root, fixture())))
            self.write(root, 'docs/evidence/APP-001.md', '# APP-001\n\nLocal acceptance: PASS\n\n## Handoff\nDone.\nLearnings: none\n')
            self.assertFalse(any('Learnings' in w for w in check_warnings(root, fixture())))
            self.assertFalse(any('Learnings:' in w for w in check_warnings(root, fixture(), budgets=False)))

    def test_ux_tokens_are_checked_for_contrast(self):
        good = 'Update when: x\n\n```tokens\nbackground: #F7F8FA\ntext: #17212B\nprimary: #0F766E\nonPrimary: #FFFFFF\npair: text on background\npair: onPrimary on primary\npair: primary on background ui\n```\n'
        self.assertEqual(round(cr.contrast_ratio('#17212B', '#F7F8FA'), 2), 15.33)
        self.assertEqual(round(cr.contrast_ratio('#fff', '#000'), 1), 21.0)
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.write(root, 'docs/UX.md', good)
            self.assertFalse(any('UX.md' in w for w in check_warnings(root, fixture())))
            bad = good.replace('#17212B', '#9AA5B1') + '```tokens\n```\n'
            self.write(root, 'docs/UX.md', good.replace('#17212B', '#9AA5B1'))
            self.assertTrue(any('text on background' in w and 'below 4.5' in w for w in check_warnings(root, fixture())))
            self.write(root, 'docs/UX.md', good.replace('onPrimary on primary', 'onPrimary on missing').replace('pair: text on background', 'pair: text over background'))
            found = ' '.join(check_warnings(root, fixture()))
            self.assertIn('undefined color missing', found)
            self.assertIn('unreadable pair', found)
            self.assertEqual(cr.contrast_report('no tokens block here'), ([], []))

    def test_contrast_cli(self):
        import subprocess, sys
        script = Path(__file__).parent / 'check_contrast.py'
        run = lambda *a: subprocess.run([sys.executable, str(script), *a], capture_output=True, text=True)
        self.assertEqual(run('--pair', '#17212B', '#F7F8FA').returncode, 0)
        self.assertEqual(run('--pair', '#777', '#fff').returncode, 1)
        self.assertEqual(run('--pair', '#777', '#fff', '--large').returncode, 0)
        self.assertEqual(run('--pair', 'red', '#fff').returncode, 2)
        with tempfile.TemporaryDirectory() as tmp:
            doc = Path(tmp) / 'UX.md'
            doc.write_text('```tokens\nbg: #fff\nfg: #777\npair: fg on bg\n```\n', encoding='utf-8')
            done = run(str(doc))
            self.assertEqual(done.returncode, 1)
            self.assertIn('FAIL', done.stdout)
            doc.write_text('nothing', encoding='utf-8')
            self.assertEqual(run(str(doc)).returncode, 2)

    def test_tier_and_phase_lines(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            base = 'Update when: x\n\nProfile: greenfield.\nSecurity and privacy: none.\n| D-001 | a |\n'
            self.write(root, 'docs/DECISIONS.md', base)
            self.assertTrue(any('"Tier:" line' in w for w in check_warnings(root, fixture())))
            self.assertFalse(any('Tier' in w for w in check_warnings(root, fixture(), budgets=False)))
            self.write(root, 'docs/DECISIONS.md', 'Tier: Medium (owner).\n' + base)
            self.assertTrue(any('Tier must start' in w for w in check_warnings(root, fixture())))
            self.write(root, 'docs/DECISIONS.md', 'Tier: Standard (owner, D-001). Phase: building.\n' + base)
            self.assertTrue(any('Phase must be' in w for w in check_warnings(root, fixture())))
            self.write(root, 'docs/DECISIONS.md', 'Tier: High-assurance (owner). Phase: build.\n' + base)
            self.assertFalse(any('Tier' in w or 'Phase' in w for w in check_warnings(root, fixture())))

    def test_standard_tier_in_verify_needs_quality_folder(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            base = 'Update when: x\n\nProfile: greenfield.\nSecurity and privacy: none.\n| D-001 | a |\n'
            self.write(root, 'docs/DECISIONS.md', 'Tier: Standard (owner). Phase: verify.\n' + base)
            self.assertTrue(any('docs/quality/ does not exist' in w for w in check_warnings(root, fixture())))
            self.write(root, 'docs/DECISIONS.md', 'Tier: Light (owner). Phase: verify.\n' + base)
            self.assertFalse(any('docs/quality/ does not exist' in w for w in check_warnings(root, fixture())))

    def test_profile_size_and_cross_references(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.write(root, 'docs/DECISIONS.md', 'Update when: x\n\nSecurity and privacy: not needed, own data.\n| D-001 | a |\n')
            self.assertTrue(any('"Profile:" line' in w for w in check_warnings(root, fixture())))
            self.assertFalse(any('"Profile:"' in w for w in check_warnings(root, fixture(), budgets=False)))
            self.write(root, 'docs/DECISIONS.md', 'Update when: x\n\nProfile: greenfield.\nSecurity and privacy: none.\n| D-001 | a |\n')
            self.assertFalse(any('Profile' in w for w in check_warnings(root, fixture())))
            plan = fixture()
            reqs = plan['requirements']
            rid = reqs[0]['id']
            prefix = rid.rsplit('-', 1)[0]
            self.write(root, 'docs/ARCHITECTURE.md', f'Update when: x\n\nServes {prefix}-099 and D-007 and {rid} and D-001.\n')
            found = ' '.join(check_warnings(root, plan))
            self.assertIn(f'names {prefix}-099', found)
            self.assertIn('names D-007', found)
            self.assertNotIn(f'names {rid}', found)
            plan['tasks'][0]['size'] = 'L'
            self.assertTrue(any('Large tasks' in w for w in check_warnings(root, plan)))
        plan = fixture()
        plan['tasks'][0]['size'] = 'XL'
        self.assertTrue(any('size must be S, M or L' in e for e in check_plan(plan)))
        plan['tasks'][0]['size'] = 'M'
        self.assertFalse(any('size must' in e for e in check_plan(plan)))

    def test_ignored_trial_log_is_warned_about(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.assertFalse(any('trial-log' in w for w in check_warnings(root, fixture())))
            self.write(root, '.gitignore', 'node_modules/\ntrial-log/\n')
            self.assertTrue(any('excludes trial-log' in w for w in check_warnings(root, fixture())))
            self.write(root, '.gitignore', 'node_modules/\n')
            self.assertFalse(any('trial-log' in w for w in check_warnings(root, fixture())))


if __name__ == '__main__':
    unittest.main(verbosity=2)
