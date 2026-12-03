from threading import Thread, current_thread
import time

class First(Thread):
  def run(self):
    for _ in range(5):
      print(f"Cheeku.....")
      time.sleep(0.7)

class Secound(Thread):
  def run(self):
    for _ in range(5):
      print(f"Peeku......")
      time.sleep(1.3)

t1 = First() # New/Born State
t2 = Secound() # New/Born State

t1.start() # run() ---> First
t2.start() # run() ---> Secound

