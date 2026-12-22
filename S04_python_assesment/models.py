"""
models.py for the order class and related logic.

"""
import logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s  %(levelname)s  %(message)s")

from transform import clean_price, apply_discount

class Order:
    "Order class to represent an order with items and customer information"
    def __init__(self, order_id, customer):
        "initialize the Order object with order_id, customer, and an empty list of items"
        self.order_id = order_id     
        self.customer = customer     
        self.items = []              

    def add_item(self, item_name, item_price):   
        "add an item to the order's list of items"
        self.items.append((item_name, item_price))

    def total(self):                   
        "calculate the total price of the order, applying discounts and handling errors"
        total = 0
        for name, price in self.items:
            try:
                total = total + clean_price(price)
            except (TypeError, ValueError, AttributeError):
                logging.warning("Item '%s' has no price, skipping it", name)   
            finally:
                logging.info("Checked item '%s'", name)  
             
        total = apply_discount(total, 10) 
        return total