"""Issue #358: faltaba disassociateOptimizationRulesFromAdGroup.

Sin red: cliente falso que captura la peticion construida.

"""

import unittest

from ad_api.api.sd import OptimizationRules


class FakeOptimizationRules(OptimizationRules):
    def __init__(self):
        self.captured = None

    def _request(self, path, **kwargs):
        self.captured = (path, kwargs)
        return 'ok'


class TestDisassociate(unittest.TestCase):
    def test_method_exists_and_builds_request(self):
        client = FakeOptimizationRules()
        result = client.disassociate_optimization_rules_from_ad_group(
            123456789,
            body={'optimizationRuleIds': ['rule-1']},
        )
        self.assertEqual(result, 'ok')
        path, kwargs = client.captured
        self.assertEqual(
            path, '/sd/adGroups/123456789/optimizationRules/disassociate')
        self.assertIn('rule-1', str(kwargs.get('data')))


if __name__ == '__main__':
    unittest.main()
