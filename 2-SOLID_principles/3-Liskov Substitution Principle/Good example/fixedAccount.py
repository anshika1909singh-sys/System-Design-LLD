from account import BankAccount

class FixedAccount(BankAccount):
    def deposit(self, account_no: int, amount: int) -> None:
        self.balance += amount
        print(f"Account {account_no} is credited with {amount}")
        print(f"Total balance is {self.balance}")