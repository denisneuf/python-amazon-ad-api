import unittest

from ad_api.base.client import Client


class DebugMaskingTestCase(unittest.TestCase):
    def test_authorization_is_masked(self):
        headers = {
            'Authorization': 'Bearer Atza|SECRETTOKENVALUE',
            'Amazon-Advertising-API-ClientId': 'amzn1.application-oa2-client.abc',
            'Content-Type': 'application/json',
        }

        masked = Client._masked_headers(headers)

        self.assertEqual(masked['Authorization'], 'Bearer ***')
        self.assertNotIn('SECRETTOKENVALUE', str(masked))
        self.assertEqual(
            masked['Amazon-Advertising-API-ClientId'],
            'amzn1.application-oa2-client.abc',
        )
        # The original headers must stay untouched: they are what goes out.
        self.assertEqual(headers['Authorization'], 'Bearer Atza|SECRETTOKENVALUE')

    def test_headers_without_authorization_pass_through(self):
        headers = {'Content-Type': 'application/json'}

        self.assertEqual(Client._masked_headers(headers), headers)


if __name__ == '__main__':
    unittest.main(verbosity=2)
