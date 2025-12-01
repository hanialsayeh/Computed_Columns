#!/usr/bin/env python3
"""Main entry point for the project"""

import logging
import argparse
from src.steps import step1_module, step2_module, step3_module, step4_module, step5_module, step6_module

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def main():
    parser = argparse.ArgumentParser(description="Run the 6-step process")
    parser.add_argument("--steps", nargs="*", type=int, help="Specify steps to run (1-6). Default: all")
    args = parser.parse_args()

    steps_to_run = args.steps if args.steps else [1, 2, 3, 4, 5, 6]
    logging.info(f"Steps to run: {steps_to_run}")

    for step in steps_to_run:
        logging.info(f"Executing Step {step}")
        if step == 1:
            step1_module.run_step1()
        elif step == 2:
            step2_module.run_step2()
        elif step == 3:
            step3_module.run_step3()
        elif step == 4:
            step4_module.run_step4()
        elif step == 5:
            step5_module.run_step5()
        elif step == 6:
            step6_module.run_step6()

if __name__ == "__main__":
    main()
