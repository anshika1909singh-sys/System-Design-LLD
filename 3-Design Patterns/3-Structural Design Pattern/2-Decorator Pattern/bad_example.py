# Inheriting many classes for getting a sub-class creates class explosion
from abc import ABC, abstractmethod

class Beverage(ABC):
    @abstractmethod
    def get_description(self):
        pass

    @abstractmethod
    def get_cost(self):
        pass

class Coffee(Beverage):
    def get_description(self):
        return "Plain Coffee"

    def get_cost(self):
        return 20


class CoffeeWithMilk(Coffee):
    def get_description(self):
        return "Coffee With Milk"

    def get_cost(self):
        return 30

# Now if want to add more description, we will create a new class inheriting the above class
# If we create like this, then there will be 2 to power n subclasses which leads to class explosion


coffee1 = Coffee()
print(coffee1.get_description)
print(coffee1.get_cost)

coffee1 = CoffeeWithMilk()
print(coffee1.get_description)
print(coffee1.get_cost)