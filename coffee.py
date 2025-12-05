# coffee.py
from typing import List
from order import Order
from customer import Customer


class Coffee:
    _all = []

    def __init__(self, name: str):
        self.name = name
        Coffee._all.append(self)


    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, val):
        if not isinstance(val, str):
            raise TypeError("name must be a string")
        val = val.strip()
        if len(val) < 3:
            raise ValueError("coffee name must be at least 3 characters")
        self._name = val
    def orders(self) -> List[Order]:
        return [o for o in Order.all() if o.coffee is self]

    def customers(self) -> List[Customer]:
        uniq = []
        for o in self.orders():
            if o.customer not in uniq:
                uniq.append(o.customer)
        return uniq