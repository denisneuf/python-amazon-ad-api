import os
import unittest
from unittest import mock

from ad_api.base.credential_provider import CredentialProvider

CODE_CREDENTIALS = {
    'refresh_token': 'code-refresh-token',
    'client_id': 'code-client-id',
    'client_secret': 'code-client-secret',
}

ENV_CREDENTIALS = {
    'AD_API_REFRESH_TOKEN': 'env-refresh-token',
    'AD_API_CLIENT_ID': 'env-client-id',
    'AD_API_CLIENT_SECRET': 'env-client-secret',
}


class CredentialPrecedenceTestCase(unittest.TestCase):
    def test_code_dict_beats_env_vars(self):
        # The documented order is code dict > env vars > credentials.yml.
        # Passing credentials in code while AD_API_* variables are set must
        # use the dict, not silently operate with the env account.
        with mock.patch.dict(os.environ, ENV_CREDENTIALS, clear=False):
            provider = CredentialProvider(credentials=dict(CODE_CREDENTIALS))

        self.assertEqual(provider.credentials['client_id'], 'code-client-id')
        self.assertEqual(provider.credentials['refresh_token'], 'code-refresh-token')
        self.assertEqual(provider.source, 'code')

    def test_env_vars_used_when_no_code_dict(self):
        with mock.patch.dict(os.environ, ENV_CREDENTIALS, clear=False):
            provider = CredentialProvider()

        self.assertEqual(provider.credentials['client_id'], 'env-client-id')
        self.assertEqual(provider.source, 'env')


if __name__ == '__main__':
    unittest.main(verbosity=2)
