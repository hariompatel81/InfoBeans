from threading import Thread
import time

class First(Thread):
  def run(self):
    for _ in range(5):
      print("First Thread t1......")
      time.sleep(1)

class Secound(Thread):
  def run(self):
    for _ in range(5):
      print("Secound Thread t2......")
      time.sleep(1.5)

class Third(Thread):
  def run(self):
    for _ in range(5):
      print("Third Thread t3.......")
      time.sleep(1.1)

t1 = First() # main
t2 = Secound() # main
t3 = Third() # main
t1.start() # main
print(f"T1 : {t1.is_alive()}")
t1.join(timeout=6) # main stoped
print(f"T1 : {t1.is_alive()}") # main resume
t2.start()
t3.start()