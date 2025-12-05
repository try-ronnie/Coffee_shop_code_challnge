# debug.py

from customer import Customer
from coffee import Coffee
from order import Order

def reset_data():
    """Clear in-memory lists so debug runs fresh each time."""
    Order._all.clear()
    Customer._all.clear()
    Coffee._all.clear()

def run_demo():
    reset_data()

    # Create Customers
    c1 = Customer("Ronnie")
    c2 = Customer("Maya")

    # Create Coffees
    latte = Coffee("Latte")
    mocha = Coffee("Mocha")

    # Create Orders
    c1.create_order(latte, 3.5)
    c1.create_order(latte, 4.5)
    c2.create_order(latte, 2.0)
    c2.create_order(mocha, 5.0)

    print("\n===== DEBUG OUTPUT =====")
    print("All Orders:", Order.all())
    print("Ronnie's Orders:", c1.orders())
    print("Ronnie's Coffees:", [c.name for c in c1.coffees()])

    print("\nLatte num_orders:", latte.num_orders())
    print("Latte average price:", latte.average_price())
    print("Latte customers:", [c.name for c in latte.customers()])

    top = Customer.most_aficionado(latte)
    print("Most Aficionado for Latte:", top.name if top else None)
    print("========================\n")

if __name__ == "__main__":
    run_demo()
