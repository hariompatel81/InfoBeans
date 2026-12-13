'''
Q10. Implement Lock

Create a bank account class with:
balance = 10000

Create two threads:
- Thread 1 withdraws ₹7000.
- Thread 2 withdraws ₹5000.
Use Lock to prevent inconsistent balance updates.
'''
from threading import Thread, current_thread, Lock
import time

class BankAcc():
  def __init__(self):
    self.lock = Lock()
    self.balance = 10000

  def withdraw(self, amount):
    with self.lock:
      if self.balance >= amount:
        time.sleep(1)
        self.balance -= amount
        print(f"{current_thread().name} withdraw successfully...")
      else:
        print(f"{current_thread().name} Insufficient Balance...")

obj1 = BankAcc()

t1 = Thread(target=obj1.withdraw, args=(7000,), name="First Thread")
t2 = Thread(target=obj1.withdraw, args=(5000,), name="Second Thread")

# t1.name = "First Thread"
# t2.name = "Second Thread"

t1.start()
t2.start()

t1.join()
t2.join()

print("Operation Done...")
