import unittest
from src.steps import step5_module

class TestStep5(unittest.TestCase):
    def test_run_step5(self):
        self.assertIsNone(step5_module.run_step5())

if __name__ == "__main__":
    unittest.main()
