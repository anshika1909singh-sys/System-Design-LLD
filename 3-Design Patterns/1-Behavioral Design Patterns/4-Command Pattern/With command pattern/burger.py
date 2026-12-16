from order import Order
from chef import Chef


class Burger:
    def __init__(self, chef:Chef):
        self.chef = chef

    def execute(self):
        print("Burger Order")
        self.chef.cook_burger()