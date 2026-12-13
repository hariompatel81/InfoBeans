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
    if amount > 0:
      self._balance += amount
    else :
      print("Invalid deposit amount")

  def display_balance(self):
    print(f"Balance : {self._balance}")

  def withdraw(self, amount):
    if amount <= 0:
      print("Invalid withdrawal amount")
    elif amount <= self._balance:
      self._balance -= amount
    else:
      print("Insufficient balance")

class SavingsAccount(BankAccount):
  def withdraw(self, amount):
    if amount <= 0:
      print("Invalid withdrawal amount")
    elif self._balance -amount >= 1000:
      self._balance -= amount
    else:
      print("Minimum balance of 1000 must be maintained") 
class CurrentAccount(BankAccount):
  def withdraw(self, amount):
    if amount <= 0:
      print("Invalid withdrawal amount")
    elif self._balance - amount >= -50000:
      self._balance -= amount
    else:
      print("Overdraft limit exceeded")

sa = SavingsAccount()
sa.deposit(100000)
sa.display_balance()
sa.withdraw(99000)
sa.display_balance()
sa.withdraw(1000)

ca = CurrentAccount()
ca.deposit(100000)
ca.display_balance()
ca.withdraw(100000)
ca.display_balance()
ca.withdraw(50000)
ca.display_balance()
ca.withdraw(50000)
ca.display_balance()
