from abc import ABC, abstractmethod


class BankAccount(ABC):
    def __init__(self, balance):
        self.balance = balance

    @abstractmethod
    def deposit(self, account_no: int, amount: int) -> None:
        pass