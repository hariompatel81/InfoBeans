'''
9. ATM Machine Simulation
Problem

Design ATM software.

Requirements

Each account should have:

account number
PIN
balance
Functionalities
Login verification
Withdraw
Deposit
Change PIN
Mini statement
Additional Challenge

Lock account after 3 wrong PIN attempts.

Concepts Practiced
encapsulation mindset
validations
object state
'''
class Account:
  def __init__(self, acc_no, pin, balance):
    self.__acc_no = acc_no
    self.__pin = pin
    self.__balance = balance

  def get_acc_no(self):
    return self.__acc_no

  def get_pin(self):
    return self.__pin

  def change_pin(self, pin):
    self.__pin = pin

  def get_balance(self):
    return self.__balance

  def deposit(self, amount):
    if amount <= 0:
      print("Amount must be greater than 0 ...")
    else:
      self.__balance += amount
      print("amount deposited sucessfully ...")

  def withdraw(self, amount):
    if amount <= 0:
      print("amount must be greater than 0...")
    elif amount > self.__balance:
      print("Insufficient balance...")
    else:
      self.__balance -= amount
      print("Amount withdraw successfully ...")
  
class ATM:

  __all_accounts = {}

  @classmethod
  def add_acc(cls, a1):
    if a1.get_acc_no() not in cls.__all_accounts:
      cls.__all_accounts[a1.get_acc_no()] = a1
    else:
      print("Account already exist...")

  @classmethod
  def login_verification(cls, a1):
    if a1.get_acc_no() in cls.__all_accounts:
      for i in range(0,3):
        pin = int(input("Enter pin :"))
        if a1.get_pin() == pin:
          return True
        else:
          print("Invalid pin ...")
      else:
        print("you completed maximum limit ...")
        return False
    else:
      print("Account not exist...")
      return False

  def withdraw(self, a1, amount):
    if a1.get_acc_no() in ATM.__all_accounts:
      if ATM.login_verification(a1):
        a1.withdraw(amount)
      else:
        print("Invalid pin ...")
    else:
      print("Account not exist ...")

  def deposit(self, a1, amount):
    if a1.get_acc_no() in ATM.__all_accounts:
      if ATM.login_verification(a1):
        a1.deposit(amount)
      else:
        print("Invalid Pin ...")
    else:
      print("Account not exist ...")

  def change_pin(self, a1, pin):
    if a1.get_acc_no() in ATM.__all_accounts:
      if ATM.login_verification(a1):
        a1.change_pin(pin)
        print("Pin changed successfully ...")
      else:
        print("Invalid pin ...")
    else:
      print("Account not exist ...")

a1 = Account(101, 1234, 1000)
a2 = Account(102, 4321, 2000)
a3 = Account(103, 5678, 1000)

ATM.add_acc(a1)
ATM.add_acc(a2)
ATM.add_acc(a3)

atm = ATM()
atm.withdraw(a1, 200)
atm.deposit(a1, 1000000)
atm.change_pin(a1, 1212)