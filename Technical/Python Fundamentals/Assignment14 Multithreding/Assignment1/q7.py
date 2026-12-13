'''
Q7. Thread using target and class

Implement the same task using two approaches:
1. Thread(target=function)
2. Inheriting from Thread class.
'''
from threading import Thread, current_thread

class Task(Thread):
  def run(self):
    print(f'Hiii....{current_thread().name}')

def task():
  print(f'Hiii....{current_thread().name}')

t1 = Task()
t2 = Thread(target=task, name="Second Thread")

t1.name = "First Thread"

t1.start()
t2.start()
