import tempfile
import unittest
from pathlib import Path

import upgrade_project


class UpgradeTests(unittest.TestCase):
    def make(self, text):
        root = Path(tempfile.mkdtemp())
        (root / 'docs').mkdir()
        (root / 'docs/DECISIONS.md').write_text(text)
        return root

    def test_old_project_gets_tier_and_phase(self):
        out = ' '.join(upgrade_project.report(self.make('## Status\nMode: x.\n')))
        self.assertIn('Tier:', out)
        self.assertIn('Phase:', out)

    def test_current_project_is_clean(self):
        text = 'Tier: Standard (owner).\nPhase: build.\nProfile: greenfield.\nSecurity and privacy: D-001.\n'
        root = self.make(text)
        (root / 'docs/LEARNINGS.md').write_text('x')
        (root / 'docs/quality').mkdir()
        self.assertEqual(upgrade_project.report(root), ['Nothing to adopt: the project matches the current skill.'])


if __name__ == '__main__':
    unittest.main()
