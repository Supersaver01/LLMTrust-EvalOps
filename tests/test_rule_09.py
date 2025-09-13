import unittest
from llmtrust_evalops.models.asset import Asset
from llmtrust_evalops.rules.rule_09 import Rule09
class TestRule09(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'regression_gate': False}); self.assertIsNotNone(Rule09().evaluate(asset))
