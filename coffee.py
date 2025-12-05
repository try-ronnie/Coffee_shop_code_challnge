# coffee.py

from order import Order  # safe, because Order imports Coffee only inside setters

class Coffee:
    _all = []

    def __init__(self, name):
        self.name = name
        Coffee._all.append(self)

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not isinstance(value, str):
            raise TypeError("coffee name must be a string")
        value = value.strip()
        if len(value) < 3:
            raise ValueError("coffee name must be at least 3 characters")
        self._name = value

    def orders(self):
        return [o for o in Order.all() if o.coffee is self]

    def customers(self):
        result = []
        for o in self.orders():
            if o.customer not in result:
                result.append(o.customer)
        return result

    def num_orders(self):
        return len(self.orders())

    def average_price(self):
        orders = self.orders()
        if not orders:
            return 0.0
        return sum(o.price for o in orders) / len(orders)

    @classmethod
    def all(cls):
        return list(cls._all)
