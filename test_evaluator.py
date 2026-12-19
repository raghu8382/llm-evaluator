import unittest
from evaluator import score,evaluate
class EvaluationTests(unittest.TestCase):
    def test_exact(self):
        self.assertEqual(score("Hello, world!","hello world")["token_f1"],1)
    def test_mismatch(self):
        value=score("the result is 42","the result is 24",["42"])
        self.assertFalse(value["required_pass"])
        self.assertEqual(value["token_f1"],.75)
    def test_empty(self):
        self.assertIsNone(evaluate([])["mean_token_f1"])
    def test_phrase_boundary(self):
        self.assertFalse(score("cat","catalog",["cat"])["required_pass"])
