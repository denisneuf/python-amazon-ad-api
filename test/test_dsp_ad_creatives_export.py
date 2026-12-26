import unittest


class DspAdCreativesExportTestCase(unittest.TestCase):
    def test_dsp_ad_creatives_importable_from_dsp_package(self):
        from ad_api.api.dsp import DspAdCreatives

        for method in (
            'create_ad_creative',
            'list_ad_creatives',
            'update_ad_creative',
            'list_ad_creative_moderation',
            'list_component_moderation',
            'preview_ad_creative',
            'validate_ad_creative',
            'update_ad_experiences',
            'list_ad_experiences',
        ):
            self.assertTrue(hasattr(DspAdCreatives, method), method)

    def test_dsp_creatives_still_importable(self):
        # The Sponsored Display family in the same file stays as it is.
        from ad_api.api.dsp import DspCreatives

        self.assertTrue(hasattr(DspCreatives, 'list_creatives'))


if __name__ == '__main__':
    unittest.main(verbosity=2)
