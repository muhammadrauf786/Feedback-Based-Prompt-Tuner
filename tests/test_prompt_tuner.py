import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

class TestPromptTuner(unittest.TestCase):
    def test_imports(self):
        import prompt_tuner
        self.assertTrue(hasattr(prompt_tuner, 'get_llm_response'))
        self.assertTrue(hasattr(prompt_tuner, 'evaluate_output'))
        self.assertTrue(hasattr(prompt_tuner, 'rewrite_prompt'))

if __name__ == '__main__':
    unittest.main()
