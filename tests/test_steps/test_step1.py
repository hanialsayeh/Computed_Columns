import unittest
from src.steps import step1_module

class TestStep1(unittest.TestCase):
    def test_run_step1(self):
        self.assertIsNone(step1_module.run_step1())

if __name__ == "__main__":
    unittest.main()
