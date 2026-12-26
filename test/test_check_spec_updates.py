import importlib.util
import json
import unittest
from pathlib import Path
from unittest import mock

SCRIPT = Path(__file__).resolve().parent.parent / 'scripts' / 'check_spec_updates.py'
spec = importlib.util.spec_from_file_location('check_spec_updates', SCRIPT)
checker = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checker)

GOOD = json.dumps({'openapi': '3.0.0', 'paths': {}}).encode()


class FakeResponse:
    def __init__(self, data):
        self._data = data

    def read(self):
        return self._data

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False


class RemoteHashTestCase(unittest.TestCase):
    def setUp(self):
        patcher = mock.patch.object(checker.time, 'sleep', lambda _: None)
        patcher.start()
        self.addCleanup(patcher.stop)

    def test_transient_failure_recovers_on_retry(self):
        calls = []

        def flaky(request, timeout):
            calls.append(1)
            if len(calls) < 3:
                raise OSError('connection reset')
            return FakeResponse(GOOD)

        with mock.patch.object(checker.urllib.request, 'urlopen', flaky):
            digest, size, error = checker.remote_hash('https://example.test/c.json')
        self.assertIsNone(error)
        self.assertEqual(size, len(GOOD))
        self.assertEqual(len(calls), 3)

    def test_truncated_json_is_not_a_contract(self):
        with mock.patch.object(checker.urllib.request, 'urlopen',
                               lambda request, timeout: FakeResponse(b'{"openapi":')):
            digest, size, error = checker.remote_hash('https://example.test/c.json')
        self.assertEqual(digest, '')
        self.assertIn('not valid JSON', error)

    def test_unreachable_after_retries(self):
        def down(request, timeout):
            raise OSError('name resolution failed')

        with mock.patch.object(checker.urllib.request, 'urlopen', down):
            digest, size, error = checker.remote_hash('https://example.test/c.json')
        self.assertEqual(digest, '')
        self.assertIn('name resolution', error)


class CheckTestCase(unittest.TestCase):
    def test_unreachable_goes_to_errors_not_changes(self):
        catalog = {'Broken': {'url': 'https://example.test/b.json',
                              'sha256': 'x' * 64, 'modules': ['m.py']}}
        with mock.patch.object(checker, 'remote_hash',
                               return_value=('', 0, 'boom')):
            changes, errors = checker.check(['Broken'], catalog)
        self.assertEqual(changes, [])
        self.assertEqual(len(errors), 1)
        self.assertEqual(errors[0]['status'], 'unreachable')

    def test_content_change_still_reported(self):
        catalog = {'Moved': {'url': 'https://example.test/m.json',
                             'sha256': 'a' * 64, 'modules': ['m.py']}}
        with mock.patch.object(checker, 'remote_hash',
                               return_value=('b' * 64, 123, None)):
            changes, errors = checker.check(['Moved'], catalog)
        self.assertEqual(errors, [])
        self.assertEqual(changes[0]['status'], 'content_changed')


if __name__ == '__main__':
    unittest.main(verbosity=2)
