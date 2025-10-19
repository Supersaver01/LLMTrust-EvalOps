import unittest
from llmtrust_evalops.engine.normalizer import normalize_inventory
class TestNormalizer(unittest.TestCase):
    def test_list(self): self.assertEqual(normalize_inventory([]), [])
