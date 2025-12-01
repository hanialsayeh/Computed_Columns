"""Step 4 module"""
import logging
logging.basicConfig(level=logging.INFO)

from src.core import connect_to_db, query_llm, arrange_files

def run_step4():
    """Run step 4 (placeholder)"""
    logging.info("Running Step 4...")
    connect_to_db()
    query_llm("Step 4 processing")
    arrange_files("/path/to/files")
