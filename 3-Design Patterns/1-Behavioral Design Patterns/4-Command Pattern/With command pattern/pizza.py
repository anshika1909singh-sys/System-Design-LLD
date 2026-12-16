from order import Order
from chef import Chef


class Pizza:
    def __init__(self, chef:Chef):
        self.chef = chef

    def execute(self):
        print("Pizza Order")
        self.chef.cook_pizza()