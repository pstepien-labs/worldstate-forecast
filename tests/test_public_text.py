"""Public descriptions follow the methodology in force (owner request 04.12.2026: no outdated text anywhere public)."""
import os
import re
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))


def read(p):
    with open(os.path.join(ROOT, p), encoding='utf-8') as f:
        return f.read()


METHOD = re.search(r'^METHODOLOGY=(\S+)', read('editions/CURRENT.md'), re.M).group(1)


class PublicTextTest(unittest.TestCase):
    def test_readme_names_the_methodology_in_force(self):
        self.assertIn(f'methodology_{METHOD}.md', read('README.md'))
        self.assertIn('world_graph/', read('README.md'))
        self.assertIn('measures', read('README.md'))

    def test_landing_page_has_no_retired_pipeline_steps(self):
        if METHOD < 'v2':
            self.skipTest('v1.x in force')
        tpl = read('site/template.html')
        for stale in ('Three blind lenses', '<h3>Red team</h3>', 'across all eight vectors', 'Lenses, aggregation'):
            self.assertNotIn(stale, tpl)
        self.assertIn('The world graph', tpl)

    def test_contributing_names_the_methodology_in_force(self):
        self.assertIn(METHOD, read('CONTRIBUTING.md'))


if __name__ == '__main__':
    unittest.main()
