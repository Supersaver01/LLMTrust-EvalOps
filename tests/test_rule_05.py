import unittest
from llmtrust_evalops.models.asset import Asset
from llmtrust_evalops.rules.rule_05 import Rule05
class TestRule05(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'hallucination_rate': 1.2}); self.assertIsNotNone(Rule05().evaluate(asset))
