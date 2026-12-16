from discountStrategy import DiscountStrategy

class DiscountService:
    def __init__(self, discountStrategy:DiscountStrategy):
        self.__strategy = discountStrategy

    def set_strategy(self, new_strategy: DiscountStrategy):
        self.__strategy = new_strategy

    def process(self, amount):
        self.__strategy.discount(amount)
