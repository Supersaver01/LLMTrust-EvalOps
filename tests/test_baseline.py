import unittest
from llmtrust_evalops.engine.baseline import compare_with_baseline
from llmtrust_evalops.models.finding import Finding
class TestBaseline(unittest.TestCase):
    def test_new_finding(self): self.assertEqual(len(compare_with_baseline([Finding("R","low","t","d","a","a","e","r")], [])),1)
