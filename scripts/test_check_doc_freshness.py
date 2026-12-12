import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from check_doc_freshness import GitError, stale_documents

HAS_GIT = shutil.which('git') is not None


def run(root, *args):
    subprocess.run(['git', '-C', str(root), '-c', 'user.name=Test', '-c', 'user.email=t@example.invalid',
                    '-c', 'commit.gpgsign=false', *args], check=True, capture_output=True)


@unittest.skipUnless(HAS_GIT, 'git is not installed')
class FreshnessTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        run(self.root, 'init', '-q')
        (self.root / 'docs/evidence').mkdir(parents=True)
        (self.root / 'docs/ARCHITECTURE.md').write_text('v1', encoding='utf-8')
        (self.root / 'README.md').write_text('v1', encoding='utf-8')
        run(self.root, 'add', '-A'); run(self.root, 'commit', '-q', '-m', 'baseline')

    def tearDown(self):
        self.tmp.cleanup()

    def add_records(self, start, count):
        for n in range(start, start + count):
            (self.root / f'docs/evidence/APP-{n:03}.md').write_text('record', encoding='utf-8')
            run(self.root, 'add', '-A'); run(self.root, 'commit', '-q', '-m', f'task {n}')

    def test_flags_documents_left_behind(self):
        self.add_records(1, 3)
        self.assertEqual(stale_documents(self.root, 3), [('README.md', 3), ('docs/ARCHITECTURE.md', 3)])

    def test_below_threshold_is_quiet(self):
        self.add_records(1, 2)
        self.assertEqual(stale_documents(self.root, 3), [])

    def test_touching_a_document_resets_its_count(self):
        self.add_records(1, 3)
        (self.root / 'docs/ARCHITECTURE.md').write_text('v2', encoding='utf-8')
        run(self.root, 'add', '-A'); run(self.root, 'commit', '-q', '-m', 'update architecture')
        self.add_records(4, 1)
        self.assertEqual(stale_documents(self.root, 3), [('README.md', 4)])

    def test_only_task_records_count(self):
        (self.root / 'docs/evidence/README.md').write_text('index', encoding='utf-8')
        (self.root / 'docs/evidence/notes.md').write_text('notes', encoding='utf-8')
        run(self.root, 'add', '-A'); run(self.root, 'commit', '-q', '-m', 'non-record files')
        self.assertEqual(stale_documents(self.root, 1), [])

    def test_shallow_clone_is_refused(self):
        self.add_records(1, 2)
        clone = self.root.parent / (self.root.name + '-shallow')
        subprocess.run(['git', 'clone', '-q', '--depth', '1', self.root.as_uri(), str(clone)], check=True, capture_output=True)
        try:
            with self.assertRaises(GitError):
                stale_documents(clone, 1)
        finally:
            shutil.rmtree(clone, ignore_errors=True)

    def test_not_a_repository(self):
        with tempfile.TemporaryDirectory() as other:
            with self.assertRaises(GitError):
                stale_documents(Path(other), 1)


if __name__ == '__main__':
    unittest.main(verbosity=2)
