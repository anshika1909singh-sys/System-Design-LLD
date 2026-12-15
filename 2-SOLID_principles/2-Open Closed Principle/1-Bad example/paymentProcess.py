class PayemntProcess:
    def pay(self, payment_method:str, amount:int):
        if payment_method == "UPI":
            print(f"UPI transaction of Rs. {amount} started.")
            print("UPI Transaction finished.")
        elif payment_method == "credit_card":
            print(f"Credit Card transaction of Rs. {amount} started.")
            print("Credit card Transaction finished.")
        elif payment_method == "net_banking":
            print(f"Net Banking transaction of Rs. {amount} started.")
            print("Net Banking Transaction finished.")

            # Initial Code is finished here
            # now if we want to add a new payment method, according to OCP Principle, we can't add an elif in this code now, otherwise it will violate the principle of OCP.

pay_p = PayemntProcess()
pay_p.pay("credit_card", 500)
