'''
Bank Account
Create a class BankAccount with fields: accountNumber, holderName, balance.
Use setters to assign values. Add a method to display balance.
'''

class BankAccount:
  __counter = 1000

  def __init__(self):
    BankAccount.__counter += 1
    self.__account_number = BankAccount.__counter 
    self.__holder_name = None
    self.__balance = 0

  def set_holder_name(self, holder_name):
    self.__holder_name = holder_name

  def deposit(self, balance):
    self.__balance += balance

  def get_account_number(self):
    return self.__account_number
  
  def get_holder_name(self):
    return self.__holder_name

  def withdraw(self,amount):
    if amount <= 0 or self.__balance < amount :
      print("Insuficient balance")
    else :
      self.__balance -= amount
      print("withdraw successfully!!!")
    
  def check_balance(self):
    print(self.__balance)

  def display(self):
    print(f"{self.__account_number}\t{self.__holder_name}\t{self.__balance}")

# user1 = BankAccount("123456789", "Hariom Patel", 4000)
# user1.display()
user1 = BankAccount()
user1.display()

user2 = BankAccount()
user2.display()

user2 = BankAccount()
user2.display()

user3 = BankAccount()
user3.display()

user4 = BankAccount()
user4.display()

user5 = BankAccount()
user5.display()

user6 = BankAccount()
user6.display()

print()
user1.set_holder_name("Hariom Patel")
print(f"User 1 account number is :{user1.get_holder_name()}")

print()
user1.check_balance()
user1.deposit(2000)
user1.check_balance()
user1.withdraw(5000)
user1.check_balance() 
user1.withdraw(1000)
user1.check_balance() 


