import unittest
from llmtrust_evalops.models.asset import Asset
from llmtrust_evalops.rules.rule_12 import Rule12
class TestRule12(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'dataset_versioned': False}); self.assertIsNotNone(Rule12().evaluate(asset))
