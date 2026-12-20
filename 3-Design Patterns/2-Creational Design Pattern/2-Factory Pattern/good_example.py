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


# Adding new class
class Pasta:
    def prepare(self):
        print("Preparing Pasta")

class Food_Factory:
    @staticmethod
    def create_food(food_type):
        if food_type == "pizza":
            return Pizza()
        elif food_type == "burger":
            return Burger()
        # Change here only
        elif food_type == "pasta":
            return Pasta()
        else:
            return None
        
# Responsible for making objects
class Restaurant_service:
    def create_order(self, food_type):
        f = Food_Factory.create_food(food_type)
        if f is None:
            print("Cannot Prepare Food")
            return None
        f.prepare()
        return f

restaurant_service = Restaurant_service()
restaurant_service.create_order("pizza")

# Now if we want to add one more class, we can directly create it and without changing anything in restaurant service we can call it

restaurant_service.create_order("pasta")
