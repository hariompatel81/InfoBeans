from threading import Thread, current_thread

class First(Thread):
  def run(self):
    for _ in range(5):
      print(f"Cheeku....")

class Secound(Thread):
  def run(self):
    for _ in range(5):
      print(f"Peecku....")

# New/Born State
t1 = First()
t2 = Secound()

t1.start() # run --->First
t2.start() # run --->Secound

