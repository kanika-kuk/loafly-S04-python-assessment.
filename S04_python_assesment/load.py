"""
load.py -  load the data into dictionary and build Order objects.

"""

from models import Order
from gateway import save_to_orders_api
import time
import logging

def build_order(rows):
    "build the order dictionary from the rows of data"
    orders = {}
    for row in rows:
        oid = row["order_id"]
        if oid not in orders:
            orders[oid] = Order(oid, row["customer"])
        orders[oid].add_item(row["item_name"], row["item_price"])
    return orders


def save_order_with_retry(order, total, max_attempts=3):
    "retry saving the order to the API with a maximum number of attempts"
    for attempt in range(1, max_attempts + 1):
        try:
            response = save_to_orders_api(order.order_id, total)
            logging.info("Order %s saved successfully", order.order_id)
            return response
        except ConnectionError as e:
            logging.warning("Attempt %s failed for order %s: %s", attempt, order.order_id, e)

            if attempt < max_attempts:
                time.sleep(2)

    logging.error("Order %s failed after %s attempts", order.order_id, max_attempts)

    return None