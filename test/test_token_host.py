import unittest
from urllib.parse import urlparse

from ad_api.auth.access_token_client import AccessTokenClient
from ad_api.base.client import Client
from ad_api.base.marketplaces import Marketplaces

DUMMY = {
    'refresh_token': 'Atzr|IQEBTESTREFRESHTOKENPLACEHOLDER',
    'client_id': 'amzn1.application-oa2-client.testclientid',
    'client_secret': 'testclientsecret',
}


class TokenHostTestCase(unittest.TestCase):
    def test_default_host_stays_na(self):
        auth = AccessTokenClient(credentials=DUMMY)
        self.assertEqual(auth.host, 'api.amazon.com')

    def test_host_override(self):
        auth = AccessTokenClient(credentials=DUMMY, host='api.amazon.co.jp')
        self.assertEqual(auth.host, 'api.amazon.co.jp')

    def test_marketplace_token_urls(self):
        self.assertEqual(urlparse(Marketplaces.JP.token_url).hostname, 'api.amazon.co.jp')
        self.assertEqual(urlparse(Marketplaces.AU.token_url).hostname, 'api.amazon.co.jp')
        self.assertEqual(urlparse(Marketplaces.EU.token_url).hostname, 'api.amazon.co.uk')
        self.assertEqual(urlparse(Marketplaces.NA.token_url).hostname, 'api.amazon.com')

    def test_client_wires_region_host(self):
        client = Client(credentials=DUMMY, marketplace=Marketplaces.JP)
        self.assertEqual(client._auth.host, 'api.amazon.co.jp')

    def test_client_default_marketplace_host(self):
        client = Client(credentials=DUMMY)
        self.assertEqual(client._auth.host, 'api.amazon.co.uk')

    def test_get_auth_calls_region_token_endpoint(self):
        captured = {}

        def fake_request(url, data, headers):
            captured['url'] = url
            return {
                'access_token': 'Atza|test',
                'refresh_token': DUMMY['refresh_token'],
                'token_type': 'bearer',
                'expires_in': 3600,
            }

        auth = AccessTokenClient(credentials=DUMMY, host='api.amazon.co.jp')
        auth._request = fake_request
        auth.get_auth()
        self.assertEqual(captured['url'], 'https://api.amazon.co.jp/auth/o2/token')


if __name__ == '__main__':
    unittest.main(verbosity=2)
