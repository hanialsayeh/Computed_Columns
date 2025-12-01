import unittest
from src.steps import step4_module

class TestStep4(unittest.TestCase):
    def test_run_step4(self):
        self.assertIsNone(step4_module.run_step4())

if __name__ == "__main__":
    unittest.main()
