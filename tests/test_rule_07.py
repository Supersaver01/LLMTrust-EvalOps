import unittest
from llmtrust_evalops.models.asset import Asset
from llmtrust_evalops.rules.rule_07 import Rule07
class TestRule07(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'cost_per_1k_tokens': 2.0}); self.assertIsNotNone(Rule07().evaluate(asset))
