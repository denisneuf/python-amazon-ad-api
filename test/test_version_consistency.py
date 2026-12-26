import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class VersionConsistencyTestCase(unittest.TestCase):
    def test_version_lives_only_in_version_py(self):
        # ad_api/version.py is the single source of the version: setup.py
        # reads it when building and setup.cfg declares none. They drifted
        # before (v2.6.16 shipped with version.py still saying 2.6.15),
        # which is why nobody may write a version literal anywhere else.
        setup_py = (ROOT / 'setup.py').read_text(encoding='utf-8')
        self.assertIsNone(
            re.search(r"version\s*=\s*['\"][0-9]", setup_py),
            'setup.py declares a version literal; read ad_api/version.py',
        )
        setup_cfg = (ROOT / 'setup.cfg').read_text(encoding='utf-8')
        self.assertIsNone(
            re.search(r'^version\s*=', setup_cfg, re.MULTILINE),
            'setup.cfg declares a version; ad_api/version.py is the source',
        )

    def test_version_py_declares_a_version(self):
        text = (ROOT / 'ad_api' / 'version.py').read_text(encoding='utf-8')
        match = re.search(r'__version__\s*=\s*"([^"]+)"', text)
        self.assertIsNotNone(match)
        self.assertRegex(match.group(1), r'^\d+\.\d+\.\d+$')


if __name__ == '__main__':
    unittest.main(verbosity=2)
