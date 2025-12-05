# customer.py

from order import Order  # safe to import here (Order imports Customer only inside setters)

class Customer:
    _all = []

    def __init__(self, name):
        self.name = name
        Customer._all.append(self)

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not isinstance(value, str):
            raise TypeError("name must be a string")
        value = value.strip()
        if not (1 <= len(value) <= 15):
            raise ValueError("name must be 1–15 characters long")
        self._name = value

    def orders(self):
        return [o for o in Order.all() if o.customer is self]

    def coffees(self):
        result = []
        for o in self.orders():
            if o.coffee not in result:
                result.append(o.coffee)
        return result

    def create_order(self, coffee, price):
        return Order(self, coffee, price)

    @classmethod
    def most_aficionado(cls, coffee):
        # build totals
        totals = {}
        for o in Order.all():
            if o.coffee is coffee:
                totals[o.customer] = totals.get(o.customer, 0) + o.price
        if not totals:
            return None
        return max(totals.items(), key=lambda pair: pair[1])[0]

    @classmethod
    def all(cls):
        return list(cls._all)
