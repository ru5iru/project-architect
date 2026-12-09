import unittest
from check_skill import check_frontmatter, parse_frontmatter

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


if __name__ == '__main__':
    unittest.main()
