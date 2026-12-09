import tempfile
import unittest
from pathlib import Path
from check_repository import check_repository
from check_skill import ROOT, check_frontmatter, heading_anchors, missing_templates, parse_frontmatter, slugify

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


class AnchorTests(unittest.TestCase):
    def test_slugify_matches_github_style(self):
        self.assertEqual(slugify('1. Explore a rough idea'), '1-explore-a-rough-idea')
        self.assertEqual(slugify('0. Capability tiers'), '0-capability-tiers')
        self.assertEqual(slugify('Use `--skill-dir` [here](x.md)'), 'use---skill-dir-here')

    def test_heading_anchors_dedupe_and_skip_code(self):
        text = '# Title\n## Setup\n```\n# not a heading\n```\n## Setup\n'
        self.assertEqual(heading_anchors(text), {'title', 'setup', 'setup-1'})

    def test_repository_links_and_anchors_resolve(self):
        import contextlib, io
        from check_skill import main
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = main()
        self.assertEqual(code, 0, out.getvalue())

    def test_broken_anchor_is_reported(self):
        import check_skill
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'a.md').write_text('# A\n[ok](b.md#real) [bad](b.md#nope) [self](#a)\n', encoding='utf-8')
            (root / 'b.md').write_text('## Real\n', encoding='utf-8')
            original = check_skill.ROOT
            check_skill.ROOT = root
            try:
                import contextlib, io
                out = io.StringIO()
                with contextlib.redirect_stdout(out):
                    check_skill.main()
            finally:
                check_skill.ROOT = original
            self.assertIn('missing anchor b.md#nope', out.getvalue())
            self.assertNotIn('missing anchor b.md#real', out.getvalue())
            self.assertNotIn('missing anchor #a', out.getvalue())


class GoldenExampleTests(unittest.TestCase):
    def test_golden_example_passes_the_baseline_checker(self):
        self.assertEqual(check_repository(ROOT / 'examples' / 'golden', baseline=True), [])

    def test_golden_example_is_labeled_illustrative(self):
        text = (ROOT / 'examples' / 'golden' / 'README.md').read_text(encoding='utf-8')
        self.assertIn('Illustrative sample', text)


if __name__ == '__main__':
    unittest.main()
