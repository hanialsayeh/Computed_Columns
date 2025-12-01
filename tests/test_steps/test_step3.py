import unittest
from src.steps import step3_module

class TestStep3(unittest.TestCase):
    def test_run_step3(self):
        self.assertIsNone(step3_module.run_step3())

if __name__ == "__main__":
    unittest.main()
