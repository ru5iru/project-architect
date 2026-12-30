import json
import subprocess
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import score  # noqa: E402


class ExamTests(unittest.TestCase):
    def setUp(self):
        self.key = json.loads((HERE / 'answer-key.json').read_text())

    def test_key_is_complete(self):
        ids = [d['id'] for d in self.key['defects']]
        self.assertEqual(ids, [f'QA-{n:02d}' for n in range(1, 31)])
        self.assertTrue(all(d['keywords'] for d in self.key['defects']))

    def test_key_not_inside_app_folder(self):
        names = {p.name for p in (HERE / 'app').rglob('*')}
        self.assertNotIn('answer-key.json', names)

    def test_scorer_matches_and_misses(self):
        result = score.score([{'title': 'SQL injection in search', 'description': 'x'}], self.key)
        self.assertEqual(result['found'], ['QA-13'])
        self.assertEqual(len(result['missed']), 29)

    def test_all_defects_present(self):
        run = subprocess.run([sys.executable, str(HERE / 'verify_key.py')], capture_output=True, text=True)
        self.assertEqual(run.returncode, 0, run.stdout[-800:])


if __name__ == '__main__':
    unittest.main()
