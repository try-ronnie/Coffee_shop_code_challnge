# order.py
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from customer import Customer
    from coffee import Coffee


class Order:
    _all = []

    def __init__(self, customer: 'Customer', coffee: 'Coffee', price: float):
        self.customer = customer
        self.coffee = coffee
        self.price = price
        Order._all.append(self)

    @property
    def customer(self):
        return self._customer

    @customer.setter
    def customer(self, val):
        from customer import Customer
        if not isinstance(val, Customer):
            raise TypeError("customer must be a Customer instance")
        self._customer = val

    @property
    def coffee(self):
        return self._coffee

    @coffee.setter
    def coffee(self, val):
        from coffee import Coffee
        if not isinstance(val, Coffee):
            raise TypeError("coffee must be a Coffee instance")
        self._coffee = val

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, val):
        if not isinstance(val, (int, float)):
            raise TypeError("price must be a number")
        val = float(val)
        if not (1.0 <= val <= 10.0):
            raise ValueError("price must be between 1.0 and 10.0")
        self._price = val

    @classmethod
    def all(cls):
        return list(cls._all)
