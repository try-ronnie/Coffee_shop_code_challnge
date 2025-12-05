from customer import Customer
from coffee import Coffee
from order import Order

def test_coffee_stats():
    Order._all.clear()
    Coffee._all.clear()
    Customer._all.clear()