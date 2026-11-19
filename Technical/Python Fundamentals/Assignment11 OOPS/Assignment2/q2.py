'''
2. Bank Account Simulation
Problem
Design a banking system using OOP.
Requirements
Each account should contain:
account number
holder name
balance
Functionalities
Deposit money
Withdraw money
Prevent withdrawal if balance insufficient
Display account summary
Maintain bank-wide interest rate as class variable
Add static method to validate minimum balance rule
Concepts Practiced
object state management
static methods
class variables
validations
'''
class Account:

  interest_rate = 5
  MIN_BALANCE = 1000
  __counter = 0

  def __init__(self, name, balance):
    Account.__counter += 1
    self.__account_no = 1000 + Account.__counter
    self.__name = name
    self.__balance = balance

  def get_balance(self):
    return self.__balance
  
  def deposit(self, amount):
    if amount <= 0:
      print("Deposit amount must be greater than 0")
    else:
      self.__balance += amount
      print("Deposit successfully...")

  def withdraw(self, amount):
    if amount <= 0:
      print("Amount must be greater than 0...")
    elif amount > self.__balance:
      print("Insufficient balance...")
    elif not Account.check_minimum_balance(self.__balance - amount):
      print(f"Denied. minimum balance {Account.MIN_BALANCE} must be maintained...")
    else:
      self.__balance -= amount
      print("Withdraw Successfully...")
      
  def display(self):
    print(f"Account Number : {self.__account_no} Name : {self.__name} Balance : {self.__balance}")

  @staticmethod
  def check_minimum_balance(balance):
    return balance >= Account.MIN_BALANCE

a1 = Account("Hariom", 1000)
a1.display()
a1.deposit(1000)
a1.display()
a1.withdraw(500)
a1.display()
print(f"Is minimum balance ok : {Account.check_minimum_balance(a1.get_balance())}")
