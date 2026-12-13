'''
Q8. Sleep and execution

Create three threads that print their names five times.

Use time.sleep() with different delays and observe the execution order.
'''
from threading import Thread, current_thread
import time

def first():
  for i in range(5):
    print(f"Name : {current_thread().name}")
    time.sleep(0.3)
def second():
  for i in range(5):
    print(f"Name : {current_thread().name}")
    time.sleep(0.6)
def third():
  for i in range(5):
    print(f"Name : {current_thread().name}")
    time.sleep(0.9)

t1 = Thread(target=first, name = "First Thread")
t2 = Thread(target=second, name = "Second Thread")
t3 = Thread(target=third, name = "Third Thread")

# t1.name = "First Thread"
# t2.name = "Second Thread"
# t3.name = "Third Thread"

t1.start()
t2.start()
t3.start()
