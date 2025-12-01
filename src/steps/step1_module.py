"""Step 1 module"""
import logging
logging.basicConfig(level=logging.INFO)

from src.core import connect_to_db, query_llm, arrange_files

def run_step1():
    """Run step 1 (placeholder)"""
    logging.info("Running Step 1...")
    connect_to_db()
    query_llm("Step 1 processing")
    arrange_files("/path/to/files")
