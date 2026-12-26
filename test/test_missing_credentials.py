import os
import unittest
from unittest import mock

from ad_api.base.credential_provider import CredentialProvider, MissingCredentials


class MissingCredentialsTestCase(unittest.TestCase):
    def test_incomplete_code_dict_raises_missing_credentials(self):
        incomplete = {
            'refresh_token': 'code-refresh-token',
            'client_id': 'code-client-id',
            # client_secret missing on purpose
        }
        with mock.patch.dict(os.environ, {}, clear=True):
            with self.assertRaises(MissingCredentials) as raised:
                CredentialProvider(credentials=incomplete)

        self.assertIn('client_secret', str(raised.exception))

    def test_unknown_account_raises_missing_credentials(self):
        with mock.patch.dict(os.environ, {}, clear=True):
            with self.assertRaises(MissingCredentials):
                CredentialProvider(account='account_that_does_not_exist_xyz')


if __name__ == '__main__':
    unittest.main(verbosity=2)
