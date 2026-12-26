import unittest
from unittest import mock

from ad_api.api.sb.stores import Stores


class CreateAssetTestCase(unittest.TestCase):
    def test_path_and_method_do_not_leak_into_query_params(self):
        # sp_endpoint injects path and method into kwargs. create_asset
        # builds its own requests.post, so it must drop them instead of
        # sending them as ?path=...&method=POST.
        store = Stores.__new__(Stores)
        store.credentials = {'client_id': 'test-client'}
        store._access_token = 'test-token'
        store.user_agent = 'test'
        store.endpoint = 'https://advertising-api-eu.amazon.com'
        store.timeout = None
        store.proxies = None
        store.verify = True
        store._check_response = lambda response: response

        with mock.patch('ad_api.api.sb.stores.requests.post') as post:
            store.create_asset(b'fake-png-bytes', 'brand-1',
                               filename='logo.png')

        _, kwargs = post.call_args
        self.assertEqual(kwargs['params'], {})


if __name__ == '__main__':
    unittest.main(verbosity=2)
