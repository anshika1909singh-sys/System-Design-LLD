from withdrawableAccount import WithdrawAccount

class SavingsAccount(WithdrawAccount):
    def deposit(self, account_no: int, amount: int) -> None:
        self.balance += amount
        print(f"Account {account_no} is credited with {amount}")
        print(f"Total balance is {self.balance}")

    def withdraw(self, account_no: int, amount: int) -> None:
        if self.balance >= amount:
            self.balance -= amount
            print(f"Account {account_no} is debited with {amount}")
            print(f"Available balance is {self.balance}")
        else:
            print("Not enough balance")
            print(f"Available balance is {self.balance}")