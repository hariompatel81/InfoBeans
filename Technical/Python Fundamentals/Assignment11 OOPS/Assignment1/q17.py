'''
7. Write a Java program to create a class called "Bank" with a collection of accounts and methods to add and remove accounts, and to deposit and withdraw money. Also define a class called "Account" to maintain account details of a particular customer.
'''

class Account:
  counter = 0
  def __init__(self, name):
    Account.counter += 1
    self.__account_number = Account.counter 
    self.__holder_name = name
    self.__balance = 0

  def get_account_number(self):
    return self.__account_number

  def deposit(self, amount):
    if amount > 0:
      self.__balance += amount
    else :
      print("Invalid Amount")

  def withdraw(self, amount):
    if self.__balance >= amount and amount >= 0:
      self.__balance -= amount
      print("Withdrow successfull!!!")
    else :
      print("Invalid Amount") 

class Bank:
  def __init__(self):
    self.__customer_accounts = {}

  def add_account(self, ref):
    acc_no = ref.get_account_number()
    self.__customer_accounts[acc_no] = ref

  def remove_account(self, acc_no):
    if acc_no in self.__customer_accounts:
      print(self.__customer_accounts.pop(acc_no))

  def bank_customer_count(self):
    print(len(self.__customer_accounts))

a1 = Account("Hariom")
a1.deposit(1000)
a1.withdraw(500)
a2 = Account("Shyam")
a3 = Account("Sujal")
a4 = Account("Ram")
a5 = Account("Kapil")
a6 = Account("Harshit")

b1 = Bank()
b1.add_account(a1)
b1.add_account(a2)
b1.add_account(a3)
b1.add_account(a4)
b1.add_account(a5)
b1.add_account(a6)
b1.bank_customer_count()

a1_an = a1.get_account_number()
b1.remove_account(a1_an)

b1.bank_customer_count()

