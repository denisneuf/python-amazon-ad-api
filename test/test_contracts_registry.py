import hashlib
import json
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SPECS = REPO_ROOT / 'specs'


class ContractsRegistryTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = json.loads((SPECS / 'contracts.json').read_text())

    def test_every_spec_file_is_registered(self):
        # SponsoredProducts_2p.yaml is a deprecated legacy contract kept
        # on purpose without registry entry; it is the only exception.
        registered = {entry['file'] for entry in self.catalog.values()}
        on_disk = {p.name for p in SPECS.iterdir()
                   if p.is_file() and p.name != 'contracts.json'}
        self.assertEqual(on_disk - registered,
                         {'SponsoredProducts_2p.yaml'})

    def test_registered_files_exist_with_recorded_hash_and_size(self):
        for name, entry in self.catalog.items():
            path = SPECS / entry['file']
            self.assertTrue(path.exists(), f'{name}: {entry["file"]}')
            data = path.read_bytes()
            self.assertEqual(len(data), entry['size'], name)
            self.assertEqual(hashlib.sha256(data).hexdigest(),
                             entry['sha256'], name)

    def test_referenced_modules_exist(self):
        for name, entry in self.catalog.items():
            for module in entry['modules']:
                self.assertTrue((REPO_ROOT / 'ad_api' / 'api' / module).exists(),
                                f'{name}: {module}')


if __name__ == '__main__':
    unittest.main(verbosity=2)
