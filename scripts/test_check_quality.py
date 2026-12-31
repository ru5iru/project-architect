import json
import tempfile
import unittest
from pathlib import Path

import check_quality as cq
import qa_packet
import qa_probe
import project_status


def project(cases, defects=None, reqs=None):
    root = Path(tempfile.mkdtemp())
    (root / 'docs/quality').mkdir(parents=True)
    (root / 'docs/quality/test-cases.json').write_text(json.dumps({'cases': cases}))
    (root / 'docs/quality/defects.json').write_text(json.dumps({'defects': defects or []}))
    reqs = reqs or [{'id': 'FR-001', 'release': 'MVP'}, {'id': 'FR-002', 'release': 'MVP', 'risk': 'high'}]
    (root / 'docs/TASKS.json').write_text(json.dumps({'project': 'p', 'requirements': reqs, 'tasks': [
        {'id': 'T-001', 'title': 't', 'requirements': ['FR-001'], 'status': 'TODO', 'phase': 1, 'files': ['a.py']}]}))
    (root / 'docs/PROJECT_SPECIFICATION.md').write_text('spec')
    return root


def case(cid, req, **kw):
    base = {'id': cid, 'requirements': [req], 'title': 'x', 'kind': 'normal', 'status': 'NOT RUN'}
    base.update(kw)
    return base


class QualityTests(unittest.TestCase):
    def test_pass_needs_evidence(self):
        root = project([case('TC-1', 'FR-001', status='PASS')])
        _, errors, _, _, _ = cq.check(root)
        self.assertEqual(len(errors), 3)
        root = project([case('TC-1', 'FR-001', status='PASS', lastRun='2026-12-30', commit='abc', evidence='pytest: 3 passed')])
        self.assertEqual(cq.check(root)[1], [])

    def test_coverage_and_negative_warnings(self):
        root = project([case('TC-1', 'FR-001', kind='normal'), case('TC-2', 'FR-002', kind='normal'), case('TC-3', 'FR-009')])
        _, _, warnings, _, _ = cq.check(root)
        text = ' '.join(warnings)
        self.assertIn('unknown requirement FR-009', text)
        self.assertIn('FR-002: high-risk requirement has no negative', text)
        self.assertIn('every case is a normal', text)
        root = project([case('TC-1', 'FR-001')])
        self.assertIn('FR-002: must-have requirement has no test case', ' '.join(cq.check(root)[2]))

    def test_defect_enums_and_regression_case(self):
        root = project([case('TC-1', 'FR-001')], [
            {'id': 'D-1', 'severity': 'huge'}, {'id': 'D-2', 'severity': 'major', 'status': 'fixed'}])
        _, errors, warnings, _, _ = cq.check(root)
        self.assertTrue(any('severity must be' in e for e in errors))
        self.assertTrue(any('no regressionCase' in w for w in warnings))

    def test_render_matches_and_detects_stale(self):
        root = project([case('TC-1', 'FR-001'), case('TC-2', 'FR-002', kind='negative')])
        self.assertEqual(cq.main([str(root), '--render']), 0)
        stats, errors, warnings, cases, defects = cq.check(root)
        self.assertEqual(cq.stale(root, cases, defects), [])
        (root / 'docs/quality/TEST_CASES.md').write_text('edited')
        self.assertTrue(cq.stale(root, cases, defects))

    def test_status_shows_quality(self):
        root = project([case('TC-1', 'FR-001', status='PASS', lastRun='d', commit='c', evidence='e')])
        info = project_status.collect(root)
        self.assertEqual(info['quality']['cases'], 1)
        self.assertIn('Quality:', project_status.render(info))

    def test_packet_excludes_notes_and_probe_runs(self):
        root = project([case('TC-1', 'FR-001')])
        packet = qa_packet.build(root, 'T-001')
        self.assertIn('TC-1', packet)
        self.assertIn('Do not read task records', packet)
        self.assertIn('unit and API tests', qa_probe.render(qa_probe.probe()))


if __name__ == '__main__':
    unittest.main()
