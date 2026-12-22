"""
transform.py -  clean the data and build Order objects.

"""

def clean_price(price):
    """convert price into a float, removing commas and whitespace"""
    return float(price.replace(",", "").strip())

def apply_discount(price, percent):
    """apply a discount to a price"""
    return price - (price * percent / 100)


