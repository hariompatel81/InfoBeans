'''
Q9. Demonstrate race condition

Create a global variable:
counter = 0

Create two threads that increment the counter 1,000,000 times each.
- Execute without a lock.
- Execute with a lock.
- Compare the results.
'''
from threading import Thread, Lock, current_thread

###################################### using class ###########################################

class MyThread():
  counter = 0
  def __init__(self):
    super().__init__()
    self.lock = Lock()

  def without_lock(self):
    for _ in range(1000000):
      # print(current_thread().name)
      MyThread.counter += 1

    print(f'MyThread {current_thread().name} : {MyThread.counter}')

  def with_lock(self):
    self.lock.acquire()
    for _ in range(1000000):
      # print(current_thread().name)
      MyThread.counter += 1

    print(f'MyThread {current_thread().name} : {MyThread.counter}')
    self.lock.release()

# with lock
obj1 = MyThread()

th1 = Thread(target=obj1.without_lock, name="th1 with lock")
th2 = Thread(target=obj1.without_lock, name="th2 with lock")

# th1.name = "th1 with lock"
# th2.name = "th2 with lock"

th1.start()
th2.start()

th1.join()
th2.join()

print(f"Execution Complited...")

# without lock
th3 = Thread(target=obj1.with_lock, name="th3 without lock")
th4 = Thread(target=obj1.with_lock, name="th4 without lock")

# th3.name = "th3 without lock"
# th4.name = "th4 without lock"

th3.start()
th4.start()

th3.join()
th4.join()

print(f"Execution Complited...")

####################################### with function #################################################

counter = 0
lock = Lock()

def increment_with_lock():
  global counter
  for i in range(100000):
    with lock:
      # print(current_thread().name)
      counter += 1
  print(f"{current_thread().name} : {counter}")

def increment_without_lock():
  global counter
  for i in range(100000):
    # print(current_thread().name)
    counter += 1
  print(f"{current_thread().name} : {counter}")

# without lock
t1 = Thread(target=increment_without_lock, name="First Thread without lock")
t2 = Thread(target=increment_without_lock, name="Secound Thread without lock")

# t1.name = "First Thread without lock"
# t2.name = "Secound Thread without lock"

t1.start()
t2.start()

t1.join()
t2.join()

print(f"Without lock (Expected 200000) {counter}")

#with lock
counter = 0
t3 = Thread(target=increment_with_lock, name="third thread with lock")
t4 = Thread(target=increment_with_lock, name="fourth thread with lock")

# t3.name = "third thread with lock"
# t4.name = "fourth thread with lock"

t3.start()
t4.start()

t3.join()
t4.join()

print(f"With lock (Expected 200000) {counter}")
