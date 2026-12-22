"""
config.py to keep the settings in one place.

"""

import os
from dotenv import load_dotenv

load_dotenv()

SETTINGS = {
    "currency": "INR",
    "input_file": "../raw_orders.csv",
    "api_key": os.getenv("API_KEY"),
    "discount_percent": 10,   
    "max_retries": 3     
}
