import unittest
from src.core import connect_to_db, query_llm, arrange_files

class TestCoreModules(unittest.TestCase):
    def test_connect_to_db(self):
        self.assertEqual(connect_to_db(), "db_connection")

    def test_query_llm(self):
        self.assertEqual(query_llm("test"), "llm_response")

    def test_arrange_files(self):
        self.assertIsNone(arrange_files("/tmp"))

if __name__ == "__main__":
    unittest.main()
