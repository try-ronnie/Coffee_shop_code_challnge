# customer.py
from typing import List
from order import Order
from coffee import Coffee

class Customer:
    _all = []

    def __init__(self, name: str):
        self.name = name
        Customer._all.append(self)
    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, val):
        if not isinstance(val, str):
            raise TypeError("name must be a string")
        val = val.strip()
        if not (1 <= len(val) <= 15):
            raise ValueError("name must be 1-15 characters")
        self._name = val
    def orders(self) -> List[Order]:
        return [o for o in Order.all() if o.customer is self]
