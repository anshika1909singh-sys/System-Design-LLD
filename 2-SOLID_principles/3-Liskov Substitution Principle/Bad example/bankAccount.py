from abc import ABC, abstractmethod

class BankAccount(ABC):

    @abstractmethod
    def deposit(self, account_no:int, amount:int, balance = 10000):
        pass

    @abstractmethod
    def withdraw(self, account_no:int, amount:int, balance = 10000):
        pass

class SavingsAccount(BankAccount):
    def deposit(self, account_no, amount, balance = 10000):
        balance += amount
        print(f"Account {account_no} is creditd with {amount}")
        print(f"Total Balance is {balance}")


    def withdraw(self, account_no, amount, balance = 10000):
        if balance >= amount:
            balance -= amount
            print(f"Account {account_no} is debited with {amount}")
            print(f"Available balance is {balance}")

        else:
            print("Not enough balance")
            print(f"Available balance is {balance}")

# Since fixed deposit accounts can not be used to withdraw money, so here the fixed deposit is inforced to inherit the abstract method of Parent class, that is why it is wrong. 
class FixedDeposit(BankAccount):
    def deposit(self, account_no, amount, balance = 10000):
        balance += amount
        print(f"Account {account_no} is creditd with {amount}")
        print(f"Total Balance is {balance}")


    def withdraw(self, account_no, amount, balance = 10000):
        raise Exception("Cannot withdraw from FD")



ba = BankAccount
sa = SavingsAccount()
sa.deposit(101, 1000)


# THis will raise an exception

fd = FixedDeposit()
fd.withdraw(101, 500)