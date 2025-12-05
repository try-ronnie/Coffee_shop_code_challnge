from customer import Customer
from coffee import Coffee
from order import Order

def test_coffee_stats():
    Order._all.clear()
    Coffee._all.clear()
    Customer._all.clear()

    c1 = Customer("C1")
    c2 = Customer("C2")
    expresso = Coffee("Exp")
    c1.create_order(expresso, 4.0)
    c2.create_order(expresso, 6.0)
    assert expresso.num_orders() == 2
    assert abs(expresso.average_price() - 5.0) < 1e-6
    assert len(expresso.customers()) == 2