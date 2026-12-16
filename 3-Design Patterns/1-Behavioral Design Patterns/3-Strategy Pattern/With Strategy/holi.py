from discountStrategy import DiscountStrategy

class Holi(DiscountStrategy):
    def discount(self, amount):
        print(f"Applying discount of Holi on {amount} of {amount * 10 / 100}, and final price is {amount - (amount * 10 / 100)}")
