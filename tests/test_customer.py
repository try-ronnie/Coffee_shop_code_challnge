from customer import Customer
from coffee import Coffee
from order import Order


def test_customer_orders_coffees_and_most_aficionado():
    Order._all.clear()
    Customer._all.clear()
    Coffee._all.clear()

    alice = Customer("Alice")
    bob = Customer("Bob")
    latte = Coffee("Latte")
    mocha = Coffee("Mocha")

    alice.create_order(latte, 3.0)
    alice.create_order(latte, 4.0)
    bob.create_order(latte, 2.0)
    bob.create_order(mocha, 5.0)

    assert len(alice.orders()) == 2
    assert latte in alice.coffees()
    top = Customer.most_aficionado(latte)
    assert top is alice