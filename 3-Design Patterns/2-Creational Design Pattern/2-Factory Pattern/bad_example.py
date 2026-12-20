from abc import ABC, abstractmethod

class Food(ABC):
    @abstractmethod
    def prepare(self):
        pass

class Pizza:
    def prepare(self):
        print("Preparing Pizza")

class Burger:
    def prepare(self):
        print("Preparing Burger")

# Responsible for making objects
class Restaurant_service:
    def create_order(self, food_type):
        if food_type == "pizza":
            f = Pizza()
        elif food_type == "burger":
            f = Burger()
        else:
            print("Invalid food type")
            return None 
        f.prepare()
        return f

restaurant_service = Restaurant_service()
restaurant_service.create_order("pizza")


# These are tightly coupled, as we create a new class we have to add one more elif in restaurant servive
# Violates open closed principle