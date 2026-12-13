'''
Q5. Use join()

Create two threads:
- First thread prints numbers 1–10.
- Second thread prints numbers 11–20.
Ensure the main thread waits until both threads finish before printing Main thread completed.
'''
from threading import Thread, current_thread

class First(Thread):
  def run(self):
    for i in range(1, 11):
      print(f"{current_thread().name} : {i}")

class Second(Thread):
  def run(self):
    for i in range(11, 21):
      print(f"{current_thread().name} : {i}")

t1 = First()
t2 = Second()

t1.name = "First Thread"
t2.name = "Second Thread"

t1.start()
t2.start()
t1.join()
t2.join()

print(f"Main Executing Thread : {current_thread().name}")
