from chef import Chef
from waiter import Waiter
from pizza import Pizza
from burger import Burger

chef = Chef()
burger_order = Burger(chef)
pizza_order = Pizza(chef)

waiter = Waiter()
waiter.take_order(burger_order)


"""
now if we want to add one more item in the menu, we can create a more file and import it into main file directly,
no need to change the code again and again
"""
