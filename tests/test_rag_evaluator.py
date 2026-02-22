import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

class TestRagEvaluator(unittest.TestCase):
    def test_imports(self):
        import rag_evaluator
        self.assertTrue(hasattr(rag_evaluator, 'evaluate_rag'))

if __name__ == '__main__':
    unittest.main()
