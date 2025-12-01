import unittest
from src.steps import step2_module

class TestStep2(unittest.TestCase):
    def test_run_step2(self):
        self.assertIsNone(step2_module.run_step2())

if __name__ == "__main__":
    unittest.main()
