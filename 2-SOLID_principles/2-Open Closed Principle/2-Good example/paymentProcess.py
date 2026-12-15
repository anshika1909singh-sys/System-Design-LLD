"""
The core idea is create a parent class of payment method having pay as abstract class.
Then all the child classes of this pyament method will have pay method
Now create a Payment Prcoess class in which when the payment process pay the chile is called according to the need.
By doing this, instead of modifying existing code, we can create a child class of another payment type and it can be called using payement process class.
"""

# IMPLEMENTATION

from abc import ABC, abstractmethod

class PaymentMethod(ABC):

    @abstractmethod
    def pay(self, amount:int):
        pass

class UPIPayment(PaymentMethod):
    def pay(self, amount:int):
        print(f"Paying through UPI of Rs. {amount}")

class CreditCard(PaymentMethod):
    def pay(self, amount:int):
        print(f"Paying through Credit Card of Rs. {amount}")

class NetBanking(PaymentMethod):
    def pay(self, amount:int):
        print(f"Paying through Net Banking of Rs. {amount}")


## Initially there was only three modes of payment, now if we want to add one more new mode of payment, create a new child class with same abstarct method
# PayPal a new child class for extension.
class PayPal(PaymentMethod):
    def pay(self, amount:int):
        print(f"Paying through PayPal of Rs. {amount} ")


# Another class of processor
class PaymentProcessor:
    def process_payment(self, payment_method: PaymentMethod, amount:int):
        payment_method.pay(amount)

credit = CreditCard()
netbanking = NetBanking()

payment_process = PaymentProcessor()

payment_process.process_payment(credit, 1000)