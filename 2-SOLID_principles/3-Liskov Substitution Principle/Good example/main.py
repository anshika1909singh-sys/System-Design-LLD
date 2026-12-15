from savingsAccount import SavingsAccount
from fixedAccount import FixedAccount

# savings account allows both deposit and withdraw
s = SavingsAccount(100)
s.deposit(101, 1000)
s.withdraw(101, 500)

# fixed deposit only allows deposit, no withdraws
f = FixedAccount(200)
f.deposit(102, 5000)