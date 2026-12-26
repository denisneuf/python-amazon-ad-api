import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read_version(relative_path, pattern):
    text = (ROOT / relative_path).read_text(encoding='utf-8')
    match = re.search(pattern, text, re.MULTILINE)
    if match is None:
        raise AssertionError('no version found in %s' % relative_path)
    return match.group(1)


class VersionConsistencyTestCase(unittest.TestCase):
    def test_version_matches_in_the_three_places_it_lives(self):
        # The version is declared in setup.py (what setuptools builds),
        # setup.cfg (package metadata) and ad_api/version.py (what reaches
        # the User-Agent). They have drifted before: v2.6.16 shipped with
        # version.py still saying 2.6.15.
        versions = {
            'setup.py': read_version('setup.py', r"version='([^']+)'"),
            'setup.cfg': read_version('setup.cfg', r'^version\s*=\s*(\S+)'),
            'ad_api/version.py': read_version(
                'ad_api/version.py', r'__version__\s*=\s*"([^"]+)"'
            ),
        }
        self.assertEqual(
            len(set(versions.values())),
            1,
            'version mismatch: %s' % versions,
        )


if __name__ == '__main__':
    unittest.main(verbosity=2)
