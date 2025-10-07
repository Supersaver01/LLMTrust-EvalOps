import unittest
from llmtrust_evalops.models.asset import Asset
from llmtrust_evalops.rules.rule_06 import Rule06
class TestRule06(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'latency_p95_ms': 5001}); self.assertIsNotNone(Rule06().evaluate(asset))
