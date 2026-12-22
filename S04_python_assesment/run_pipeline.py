"""
run_pipeline.py to run entire pipeline: extract, transform, load.

"""

import logging

from config import SETTINGS
from extract import read_orders
from load import build_order, save_order_with_retry


def main():
    "main function to run the pipeline"
    rows = read_orders(SETTINGS["input_file"])
    orders = build_order(rows)

    # process every order
    for oid, o in orders.items():
        try:
            total = o.total()                    
            api_key = SETTINGS["api_key"]
            response = save_order_with_retry(o, total)

            if response:
                logging.info("saving order %s for %s total %s", o.order_id, o.customer, total)

        except ValueError as e:
            logging.error("Order %s processing for %s failed: %s", o.order_id, o.customer, e)                     
    


if __name__ == "__main__":
    main()
