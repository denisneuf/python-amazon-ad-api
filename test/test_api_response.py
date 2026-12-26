import unittest

from ad_api.base.api_response import ApiResponse


class ApiResponseTestCase(unittest.TestCase):
    def test_headers_are_the_headers_not_a_wrapper(self):
        headers = {'x-amzn-RateLimit-Limit': '10', 'Content-Type': 'application/json'}
        response = ApiResponse({'ok': True}, None, headers=headers)

        self.assertEqual(response.headers, headers)
        self.assertEqual(ApiResponse.set_rate_limit(response.headers), '10')

    def test_status_code_is_kept(self):
        response = ApiResponse({'ok': True}, None, headers={}, status_code=207)

        self.assertEqual(response.status_code, 207)

    def test_status_code_defaults_to_none(self):
        response = ApiResponse({'ok': True}, None, headers={})

        self.assertIsNone(response.status_code)


if __name__ == '__main__':
    unittest.main(verbosity=2)
