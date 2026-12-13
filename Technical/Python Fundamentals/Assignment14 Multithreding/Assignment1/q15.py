'''
Q15. Thread-safe shared counter

Create a counter class with:
- increment()
- decrement()
- get_value()
Execute 10 threads, each performing 10,000 operations.

Ensure the final result is correct using synchronization.
'''
from threading import Thread, Lock

class Counter():
  def __init__(self):
    self.count = 0
    self.lock = Lock()

  def increment(self):
    with self.lock:
      for _ in range(10000):
        self.count += 1

  def decrement(self):
    with self.lock:
      for _ in range(10000):
        self.count -= 1

  def get_value(self):
    with self.lock:
      return self.count

def do_increments(counter):
    counter.increment()

def do_decrements(counter):
    counter.decrement()

shared_counter = Counter()
threads = []

for _ in range(5):
  t = Thread(target=do_increments, args=(shared_counter,))
  threads.append(t)

for _ in range(5):
  t = Thread(target=do_decrements, args=(shared_counter,))
  threads.append(t)

for t in threads:
  t.start()

for t in threads:
  t.join()

print(f"Final counter value : {shared_counter.get_value()}")
