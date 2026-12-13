'''
Q1. Create your first thread

Create a program that:
- Creates two threads.
- Thread 1 prints numbers from 1 to 10.
- Thread 2 prints alphabets from A to J.
- Both threads should execute concurrently.
'''

from threading import Thread, current_thread
import time
class First(Thread):
  def run(self):
    for i in range(1,11):
      print(f"Current Thread {current_thread().name} : {i}")
      time.sleep(0.1)

class Secound(Thread):
  def run(self):
    for i in range(1,11):
      print(f"Current Thread {current_thread().name} : {chr(64 + i)}")
      time.sleep(0.15)

t1 = First()
t2 = Secound()

t1.name = "First Thread"
t2.name = "Secound Thread"

t1.start()
t2.start()
