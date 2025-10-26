import unittest
from llmtrust_evalops.models.asset import Asset
from llmtrust_evalops.rules.rule_10 import Rule10
class TestRule10(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'output_schema_validation': False}); self.assertIsNotNone(Rule10().evaluate(asset))
