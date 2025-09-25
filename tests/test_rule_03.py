import unittest
from llmtrust_evalops.models.asset import Asset
from llmtrust_evalops.rules.rule_03 import Rule03
class TestRule03(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'refusal_test_failed': True}); self.assertIsNotNone(Rule03().evaluate(asset))
