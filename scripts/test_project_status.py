import json
import tempfile
import unittest
from pathlib import Path

from project_status import collect, eligible, main, render, status_line

PLAN = {
    'project': 'Demo', 'taskPrefix': 'DEM', 'requirements': [],
    'tasks': [
        {'id': 'DEM-001', 'phase': '0 - Start', 'title': 'Setup', 'status': 'DONE', 'dependsOn': []},
        {'id': 'DEM-002', 'phase': '1 - Core', 'title': 'Feature', 'status': 'TODO', 'dependsOn': ['DEM-001'], 'size': 'M'},
        {'id': 'DEM-003', 'phase': '1 - Core', 'title': 'Later', 'status': 'TODO', 'dependsOn': ['DEM-002'], 'size': 'S'},
        {'id': 'DEM-004', 'phase': '1 - Core', 'title': 'Held', 'status': 'BLOCKED', 'dependsOn': [], 'gate': 'owner decision'},
    ],
}
LOG = ('## Status\nMode: greenfield. Open questions: 2.\nProfile: greenfield · UI · data: database · users: team · runs: hosted.\n'
       'Security and privacy: raised (D-003).\n\n| ID | Decision |\n|---|---|\n| D-001 | a |\n| D-002 | b |\n| D-003 | c |\n| D-004 | d |\n')


def project(tmp, plan=PLAN, log=LOG):
    root = Path(tmp)
    (root / 'docs').mkdir()
    (root / 'docs/TASKS.json').write_text(json.dumps(plan), encoding='utf-8')
    if log is not None:
        (root / 'docs/DECISIONS.md').write_text(log, encoding='utf-8')
    return root


class StatusTests(unittest.TestCase):
    def test_collects_the_state(self):
        with tempfile.TemporaryDirectory() as tmp:
            info = collect(project(tmp))
        self.assertEqual(info['tasks'], {'DONE': 1, 'BLOCKED': 1, 'TODO': 2})
        self.assertEqual(info['currentPhase'], '1 - Core')
        self.assertEqual([t['id'] for t in info['nextEligible']], ['DEM-002'])
        self.assertEqual(info['blocked'], [{'id': 'DEM-004', 'gate': 'owner decision'}])
        self.assertEqual(info['remainingBySize'], {'M': 1, 'S': 1, '?': 1})
        self.assertEqual(info['openQuestions'], '2')
        self.assertTrue(info['profile'].startswith('greenfield'))
        self.assertEqual(info['security'], 'raised (D-003)')
        self.assertEqual(len(info['lastDecisions']), 3)
        self.assertIn('D-004', info['lastDecisions'][-1])

    def test_render_and_missing_pieces(self):
        with tempfile.TemporaryDirectory() as tmp:
            text = render(collect(project(tmp, log=None)))
        self.assertIn('Profile: not recorded', text)
        self.assertIn('Next eligible: DEM-002 Feature', text)
        self.assertIn('Blocked: DEM-004 (gate: owner decision)', text)
        self.assertIn('No docs/TASKS.json', render(None))

    def test_eligibility_needs_done_dependencies(self):
        self.assertEqual([t['id'] for t in eligible(PLAN['tasks'])], ['DEM-002'])
        self.assertEqual(eligible([{'id': 'X', 'status': 'TODO', 'dependsOn': ['Y']}]), [])

    def test_status_line_stops_at_the_sentence(self):
        self.assertEqual(status_line('Mode: g. Open questions: 1.', 'Open questions'), '1')
        self.assertIsNone(status_line('nothing', 'Profile'))

    def test_cli_exit_codes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = project(tmp)
            self.assertEqual(main([str(root)]), 0)
            self.assertEqual(main([str(root), '--json']), 0)
            (root / 'docs/TASKS.json').write_text('[]', encoding='utf-8')
            self.assertEqual(main([str(root)]), 2)
            (root / 'docs/TASKS.json').write_text('{bad', encoding='utf-8')
            self.assertEqual(main([str(root)]), 2)
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(main([tmp]), 2)


if __name__ == '__main__':
    unittest.main(verbosity=2)
