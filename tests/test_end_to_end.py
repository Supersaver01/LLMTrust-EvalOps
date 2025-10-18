import unittest
from llmtrust_evalops.engine.orchestrator import Scanner
class TestEndToEnd(unittest.TestCase):
    def test_sample_rule_detects(self):
        data=[{"id":"x","type":"demo","name":"demo","attributes":{'eval_suite_present': False}}]
        self.assertGreaterEqual(len(Scanner().scan(data).findings),1)
