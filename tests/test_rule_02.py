import unittest
from llmtrust_evalops.models.asset import Asset
from llmtrust_evalops.rules.rule_02 import Rule02
class TestRule02(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'pii_leakage': True}); self.assertIsNotNone(Rule02().evaluate(asset))
