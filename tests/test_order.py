from customer import Customer
from coffee import Coffee
from order import Order
import pytest


def test_order_creation_and_all():
    # cleanup
    Order._all.clear()
    c = Customer("A")
    cf = Coffee("Latte")
    o = Order(c, cf, 3.5)
    assert o in Order.all()
    assert o.customer is c
    assert o.coffee is cf
    assert o.price == 3.5
