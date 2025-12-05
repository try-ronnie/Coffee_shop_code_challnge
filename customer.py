# customer.py
from typing import List
from order import Order
from coffee import Coffee

class Customer:
    _all = []

    def __init__(self, name: str):
        self.name = name
        Customer._all.append(self)
