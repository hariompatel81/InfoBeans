from threading import Thread
import time

class First(Thread):
  def run(self):
    for _ in range(5):
      print('First Thread.....')
      time.sleep(1.5)

class Secound(Thread):
  def run(self):
    for _ in range(5):
      print("Secound Thread......")
      time.sleep(1.5)

for i in range(5):
  print("main thread....")
  time.sleep(1.5)

t1 = First() # New/Born state
t2 = Secound() # New/Born state

t1.run() # run ---> First
t2.run() # run ---> Secound
