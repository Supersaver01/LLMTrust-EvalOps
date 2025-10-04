import unittest
from llmtrust_evalops.models.asset import Asset
from llmtrust_evalops.rules.rule_11 import Rule11
class TestRule11(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'human_review_required': False}); self.assertIsNotNone(Rule11().evaluate(asset))
