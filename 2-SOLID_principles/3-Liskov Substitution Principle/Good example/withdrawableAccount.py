from account import BankAccount
from abc import ABC, abstractmethod


class WithdrawAccount(BankAccount, ABC):
    @abstractmethod
    def withdraw(self, account_no: int, amount: int) -> None:
        pass
