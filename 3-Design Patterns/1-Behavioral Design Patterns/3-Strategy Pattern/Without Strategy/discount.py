class DiscountService:
    def give_discount(self, discount_type, amount):
        if discount_type == "Diwali":
            print(f"Diwali discount is given of Rs. {amount - (amount * 20 / 100)}")
        elif discount_type == "First_Order":
            print(f"First order discount is given of Rs. {amount - (amount * 15 / 100)}")
        else:
            print("No Discount")