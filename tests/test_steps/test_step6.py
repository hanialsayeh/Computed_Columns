import unittest
from src.steps import step6_module

class TestStep6(unittest.TestCase):
    def test_run_step6(self):
        self.assertIsNone(step6_module.run_step6())

if __name__ == "__main__":
    unittest.main()
