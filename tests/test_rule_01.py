import unittest
from llmtrust_evalops.models.asset import Asset
from llmtrust_evalops.rules.rule_01 import Rule01
class TestRule01(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'eval_suite_present': False}); self.assertIsNotNone(Rule01().evaluate(asset))
