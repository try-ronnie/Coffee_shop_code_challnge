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
    def coffees(self) -> List[Coffee]:
        coffees = []
        for o in self.orders():
            if o.coffee not in coffees:
                coffees.append(o.coffee)
        return coffees

    def create_order(self, coffee: Coffee, price: float) -> Order:
        # Validate coffee is Coffee instance (Order will validate too)
        return Order(self, coffee, price)

    @classmethod
    def most_aficionado(cls, coffee: Coffee):
        # sum spending per customer for the given coffee, return top customer or None
        if not isinstance(coffee, Coffee):
            raise TypeError("coffee must be a Coffee instance")
        totals = {}
        for o in Order.all():
            if o.coffee is coffee:
                totals.setdefault(o.customer, 0)
                totals[o.customer] += o.price
        if not totals:
            return None
        # return customer with max total
        return max(totals.items(), key=lambda kv: kv[1])[0]

    @classmethod
    def all(cls):
        return list(cls._all)
