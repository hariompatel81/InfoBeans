'''
Q12. Demonstrate RLock

Create a class BankAccount.

Implement:
- deposit()
- withdraw()
- display_balance()
Make withdraw() call display_balance() internally.

Use RLock to avoid deadlock when the same thread acquires the same lock again.
'''


# with lock deadlock proble arise
from threading import Thread, Lock

class BankAccount:
  def __init__(self, balance):
    self.balance = balance
    self.lock = Lock()

  def deposit(self, amount):
    print("Deposit called...")
    with self.lock:
      if amount > 0 :
        self.balance += amount
        print(f"Deposited: {amount}")
        self.display_balance()
      else:
        print("Invalid amount...")

  def withdraw(self, amount):
    print("withdraw called...")
    with self.lock:
      print("Before withdrawal ->", end=" ")
      self.display_balance()

      if self.balance >= amount:
        self.balance -= amount
        print("Withdraw successfully...")
      else:
        print("Invalid amount...")

      print("After withdrawal ->", end=" ")
      self.display_balance()

  def display_balance(self):
    print("display called...")
    with self.lock:
      print(f"Balance : {self.balance}")

obj1 = BankAccount(10000)
t1 = Thread(target=obj1.withdraw,args=(7000,))
t2 = Thread(target=obj1.withdraw,args=(4000,))

t1.start()
t2.start()


# # avoid deadlock using RLOC
# from threading import Thread,RLock

# class BankAccount:
#   def __init__(self, balance):
#     self.balance = balance
#     self.rlock = RLock()

#   def withdraw(self, amount):
#     with self.rlock:
#       print("Before withdrawal ->", end=" ")
#       self.display_balance()
#       if self.balance >= amount and amount > 0:
#         self.balance -= amount
#         print("Withdraw successfully...")
#       else:
#         print("Invalid amount...")

#       print("After withdrawal ->", end=" ")
#       self.display_balance()

#   def deposit(self, amount):
#     print("Deposit called...")
#     with self.rlock:
#       if amount > 0 :
#         self.balance += amount
#         print(f"Deposited {amount}")
#         self.display_balance()
#       else:
#         print("Invalid amount...")

#   def display_balance(self):
#     print("display called...")
#     with self.rlock:
#       print(f"Balance : {self.balance}")

# obj = BankAccount(10000)

# t1 = Thread(target=obj.withdraw, args=[7000])
# t2 = Thread(target=obj.withdraw, args=[4000])

# t1.start()
# t2.start()

# t1.join()
# t2.join()
