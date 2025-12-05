# coffee.py
from typing import List
from order import Order
from customer import Customer


class Coffee:
    _all = []

    def __init__(self, name: str):
        self.name = name
        Coffee._all.append(self)

