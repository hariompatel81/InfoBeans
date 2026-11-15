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

class Accounts:
  bank_intrest_rate = 5
  min_Balance = 1000
  counter = 0
  def __init__(self, name, balance):
    Accounts.counter += 1
    self.__account_no = 1000 + Accounts.counter
    self.__name = name
    self.__balance = balance

  def get_acc_no(self):
    return self.__account_no

  def get_name(self):
    return self.__name

  def get_balance(self):
    return self.__balance
  
  def deposit(self, balance):
    if balance <= 0:
      print("Invalide balance...")
    else :
      self.__balance += balance
      print("Deposit successfully...")

  def withdrow(self, balance):
    if self.__balance >= balance:
      self.__balance -= balance
      print("Withdrow Successfully...")
    else :
      print("Invalide Balance...")

  def check_balance(self):
    print(f"Balance : {self.__balance}")

  @staticmethod
  def check_minimum_balance(a1):
    return a1.__balance >= Accounts.min_balance


class Bank:
  all_accounts = {}
  interest_rate = 5

  def add_account(self, acc):
    if acc.get_acc_no() not in Bank.all_accounts :
      Bank.all_accounts[acc.get_acc_no] = [acc.get_acc_no(), acc.get_name(), acc.get_balance()]
      print("Account added successfully...")
    else :
      print("Account already exist...")

  def remove_account(self, acc):
    if acc.get_acc_no in Bank.all_accounts :
      Bank.all_accounts.pop(acc.get_acc_no)
      print("Account removed successfully...")
    else :
      print("Account not exist...")

  


Accounts.check_minimum_balance()
a1 = Accounts("Hariom", 1000)
a2 = Accounts("Shyam", 2000)
a1.check_balance()
a1.deposit(1000)
a1.check_balance()
a1.withdrow(500)
a1.check_balance()

b1 = Bank()
b1.add_account(a1)

