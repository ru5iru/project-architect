import tempfile
import unittest
from pathlib import Path
from check_repository import check_repository
from check_skill import ROOT, check_frontmatter, missing_templates, parse_frontmatter

GOOD = ('---\nname: project-architect\ndescription: Plan projects. Use for ideas.\n'
        'license: MIT\ncompatibility: Any agent.\nmetadata:\n  version: "1.0.0"\n---\n# Body\n')


class FrontmatterTests(unittest.TestCase):
    def test_valid_with_optional_fields(self):
        data, errors = check_frontmatter(GOOD)
        self.assertEqual(errors, [])
        self.assertEqual(data['metadata']['version'], '1.0.0')

    def test_minimal_valid(self):
        _, errors = check_frontmatter('---\nname: project-architect\ndescription: Plan.\n---\nBody\n')
        self.assertEqual(errors, [])

    def test_missing_or_unclosed_block(self):
        self.assertTrue(check_frontmatter('# no front matter')[1])
        self.assertTrue(check_frontmatter('---\nname: project-architect\n')[1])

    def test_name_rules(self):
        for bad in ('Project-Architect', '-project', 'project--architect', 'other-skill', 'a' * 65):
            text = GOOD.replace('name: project-architect', f'name: {bad}')
            self.assertTrue(check_frontmatter(text)[1], bad)

    def test_description_limit(self):
        text = GOOD.replace('Plan projects. Use for ideas.', 'x' * 1025)
        self.assertTrue(any('1024' in e for e in check_frontmatter(text)[1]))
        self.assertEqual(check_frontmatter(GOOD.replace('Plan projects. Use for ideas.', 'x' * 1024))[1], [])

    def test_missing_description(self):
        self.assertTrue(check_frontmatter('---\nname: project-architect\n---\n')[1])

    def test_compatibility_limit(self):
        text = GOOD.replace('Any agent.', 'y' * 501)
        self.assertTrue(any('compatibility' in e for e in check_frontmatter(text)[1]))

    def test_unknown_and_duplicate_keys(self):
        self.assertTrue(any('Unknown' in e for e in check_frontmatter(GOOD.replace('license: MIT', 'author: me'))[1]))
        self.assertTrue(any('Duplicate' in e for e in parse_frontmatter(GOOD.replace('license: MIT', 'name: x'))[1]))

    def test_metadata_must_be_nested_map(self):
        text = GOOD.replace('metadata:\n  version: "1.0.0"\n', 'metadata: flat\n')
        self.assertTrue(any('metadata' in e for e in check_frontmatter(text)[1]))


class TemplateCoverageTests(unittest.TestCase):
    def test_every_required_generated_file_has_a_template(self):
        self.assertEqual(missing_templates(ROOT), [])

    def test_missing_template_is_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'assets' / 'templates').mkdir(parents=True)
            missing = missing_templates(root)
            self.assertTrue(any('docs/ARCHITECTURE.md' in m for m in missing))
            self.assertFalse(any('.gitignore' in m for m in missing))
            (root / 'assets' / 'templates' / 'PROJECT_README.md').write_text('x', encoding='utf-8')
            self.assertFalse(any(m.startswith('README.md') for m in missing_templates(root)))


class GoldenExampleTests(unittest.TestCase):
    def test_golden_example_passes_the_baseline_checker(self):
        self.assertEqual(check_repository(ROOT / 'examples' / 'golden', baseline=True), [])

    def test_golden_example_is_labeled_illustrative(self):
        text = (ROOT / 'examples' / 'golden' / 'README.md').read_text(encoding='utf-8')
        self.assertIn('Illustrative sample', text)


if __name__ == '__main__':
    unittest.main()
