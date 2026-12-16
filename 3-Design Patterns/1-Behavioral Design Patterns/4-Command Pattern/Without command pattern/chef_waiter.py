class Chef:
    def cook_pasta(self):
        print("Chef is cooking pasta")
    def cook_pizza(self):
        print("Chef is cooking pizza")

class Waiter:
    def __init__(self, chef: Chef):
        self.__chef = chef

    def place_order(self, item:str):
        if item == "pasta":
            self.__chef.cook_pasta()
        if item == "pizza":
            self.__chef.cook_pizza()
        else:
            print("Cannot take order")

chef = Chef()
waiter = Waiter(chef)
waiter.place_order("pizza")


# Now if want to add one more item in chef, we can easily can but in waiter class too, we have to change it
# Burger will get more ifs when new items are added