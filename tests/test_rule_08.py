import unittest
from llmtrust_evalops.models.asset import Asset
from llmtrust_evalops.rules.rule_08 import Rule08
class TestRule08(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'model_version_pinned': False}); self.assertIsNotNone(Rule08().evaluate(asset))
