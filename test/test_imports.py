import importlib
import pkgutil
import unittest

import ad_api


class ImportsTestCase(unittest.TestCase):
    def test_every_module_imports(self):
        names = [
            module.name
            for module in pkgutil.walk_packages(ad_api.__path__, prefix='ad_api.')
        ]
        # Guard against the walk silently finding nothing (or only the top
        # packages) and the test passing without importing the API modules.
        self.assertGreater(len(names), 150)

        failures = []
        for name in names:
            try:
                importlib.import_module(name)
            except Exception as error:  # noqa: BLE001 - report every failure at once
                failures.append('%s: %s: %s' % (name, type(error).__name__, error))

        self.assertEqual(failures, [])


if __name__ == '__main__':
    unittest.main(verbosity=2)
