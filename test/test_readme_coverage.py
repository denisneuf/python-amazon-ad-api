import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def module_count(*parts):
    base = ROOT.joinpath(*parts)
    return sum(1 for path in base.rglob('*.py') if path.name != '__init__.py')


class ReadmeCoverageTestCase(unittest.TestCase):
    def test_readme_module_counts_match_the_code(self):
        # The README once claimed 30 v0 and 19 v1 modules while the
        # package shipped 159 and 21. Keep the table honest.
        readme = (ROOT / 'README.md').read_text(encoding='utf-8')
        v1 = module_count('ad_api', 'api', 'v1')
        total = module_count('ad_api', 'api')
        v0 = total - v1
        for label, count in (('v0', v0), ('v1', v1)):
            match = re.search(
                r'\| Amazon Ads API %s \| (\d+) \|' % label, readme)
            self.assertIsNotNone(match, 'README table has no %s row' % label)
            self.assertEqual(int(match.group(1)), count,
                             'README %s module count is stale' % label)
        match = re.search(r'\| \*\*Total\*\* \| \*\*(\d+)\*\* \|', readme)
        self.assertIsNotNone(match, 'README table has no Total row')
        self.assertEqual(int(match.group(1)), total,
                         'README total module count is stale')


if __name__ == '__main__':
    unittest.main(verbosity=2)
