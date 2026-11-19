'''
5. Banking System

Parent:

BankAccount

Child:

SavingsAccount
CurrentAccount

Implement withdrawal rules.
'''

class BankAccount:
  def __init__(self):
    self._balance = 0

  def deposit(self, amount):
    self._balance += amount

  def display_balance(self):
    print(f"Balance : {self._balance}")

  def withdraw(self,amount):
    self._balance -= amount


class SavingsAccount(BankAccount):
  def __init__(self):
    super().__init__()
    self.__day = 0

  def withdraw(self, amount, days):
    par_day_amount = 1
    if amount > 1 and amount < 10000:
      par_day_amount = 1
    elif amount > 10000 and amount < 20000:
      par_day_amount = 2
    elif amount > 20000 and amount < 100000:
      par_day_amount = 3
    else : 
      par_day_amount = 10

    self.deposit(days*par_day_amount)
    super().withdraw(amount)

class CurrentAccount(BankAccount):
  pass

sa = SavingsAccount()
sa.deposit(100000)
sa.display_balance()
sa.withdraw(100000, 300)
sa.display_balance()

ca = CurrentAccount()
ca.deposit(100000)
ca.display_balance()
ca.withdraw(100000)
ca.display_balance()
