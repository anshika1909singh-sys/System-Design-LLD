class Bank:
    def __init__(self, name:str, balance:float):
        self.name = name
        # Private attribute to store the balance, not directly accessible from outside the class
        self.__balance = balance

    # Getter method to access the private balance attribute
    def get_balance(self):
        print(f"{self.name}'s account balance is {self.__balance}.")

    # Setter method to modify the private balance attribute
    def set_balance(self, balance:float):
        if balance < 0:
            print("Balance cannot be negative.")
        else:
            self.__balance = balance
            print(f"Balance updated to {self.__balance}.")

    def deposit(self, amount:float):
        self.__balance += amount
        print(f"Deposited {amount}. New balance is {self.__balance}.")

    def withdraw(self, amount:float):
        if amount > self.__balance:
            print("Insufficient funds.")
        else:
            self.__balance -= amount
            print(f"Withdrew {amount}. New balance is {self.__balance}.")

    def display_balance(self):
        print(f"{self.name}'s account balance is {self.__balance}.")

acc = Bank("Alice", 1000.0)
acc.deposit(500.0)
acc.withdraw(200.0)

acc.get_balance()  # Should show the current balance
acc.set_balance(10000.0)  # Attempt to modify the private attribute using the setter method
acc.display_balance()  # Should still show the original balance, not 10000.0