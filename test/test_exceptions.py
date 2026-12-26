import unittest

from ad_api.base.exceptions import (
    AdvertisingApiException,
    AdvertisingApiInvalidParameterValueException,
    get_exception_for_content,
)


class ExceptionsTestCase(unittest.TestCase):
    def test_invalid_parameter_value_gets_its_exception(self):
        self.assertIs(
            get_exception_for_content('InvalidParameterValue'),
            AdvertisingApiInvalidParameterValueException,
        )

    def test_unknown_content_gets_generic_exception(self):
        self.assertIs(
            get_exception_for_content('SomethingElse'),
            AdvertisingApiException,
        )

    def test_text_error_can_be_read_back(self):
        exc = AdvertisingApiException(500, 'server exploded', {})
        self.assertEqual(exc.get_details(), 'server exploded')
        self.assertIsNone(exc.get_amzn_code())

    def test_dict_error_behaves_as_before(self):
        exc = AdvertisingApiException(
            400, {'code': 'BAD_REQUEST', 'details': 'missing field'}, {})
        self.assertEqual(exc.get_details(), 'missing field')
        self.assertEqual(exc.get_amzn_code(), 'BAD_REQUEST')


if __name__ == '__main__':
    unittest.main(verbosity=2)
