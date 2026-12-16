from discountStrategy import DiscountStrategy

class Diwali(DiscountStrategy):
    def discount(self, amount):
        print(f"Applying discount of Diwali on {amount} of {amount * 20 / 100}, and final price is {amount - (amount * 20 / 100)}")
