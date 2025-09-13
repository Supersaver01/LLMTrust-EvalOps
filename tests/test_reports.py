import unittest
from llmtrust_evalops.engine.orchestrator import Scanner
from llmtrust_evalops.reports.html_report import render_html
class TestReports(unittest.TestCase):
    def test_html_output(self): self.assertIn("Security Assessment", render_html(Scanner().scan([])))
