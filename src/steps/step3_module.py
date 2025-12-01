"""Step 3 module"""
import logging
logging.basicConfig(level=logging.INFO)

from src.core import connect_to_db, query_llm, arrange_files

def run_step3():
    """Run step 3 (placeholder)"""
    logging.info("Running Step 3...")
    connect_to_db()
    query_llm("Step 3 processing")
    arrange_files("/path/to/files")
