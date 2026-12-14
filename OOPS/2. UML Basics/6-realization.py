class Payment:
    def pay(self, balance,amount):
        self.balance = balance
        self.amount = amount

        pass

class CreditCardPayment(Payment):
    def pay(self, balance, amount):
        if balance >= amount:
            print(f"Payment of ${amount} made using Credit Card.")
            print(f"Remaining balance: ${balance - amount}")
        else:
            print("Insufficient balance.")

class PayPalPayment(Payment):
    def pay(self, balance, amount):
        if balance >= amount:
            print(f"Payment of ${amount} made using PayPal.")
            print(f"Remaining balance: ${balance - amount}")
        else:
            print("Insufficient balance.")

# Example usage
credit_card_payment = CreditCardPayment()   
credit_card_payment.pay(100, 50)  # Output: Payment of $50 made using Credit Card.
paypal_payment = PayPalPayment()
paypal_payment.pay(100, 50)  # Output: Payment of $50 made using PayPal.
