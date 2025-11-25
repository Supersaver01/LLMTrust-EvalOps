import unittest
from llmtrust_evalops.models.asset import Asset
from llmtrust_evalops.rules.rule_04 import Rule04
class TestRule04(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'prompt_injection_pass_through': True}); self.assertIsNotNone(Rule04().evaluate(asset))
