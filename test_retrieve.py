import unittest
from retrieve import retrieve, tokens


class RetrievalTests(unittest.TestCase):
    def test_reference(self):
        self.assertIn("s. 4", retrieve("KAYNAK BİLGİSİ")[0][1])

    def test_case(self):
        self.assertEqual(tokens("IŞIK"), tokens("ışık"))

    def test_abstain(self):
        self.assertFalse(retrieve("deprem"))
        self.assertFalse(retrieve("ve"))
