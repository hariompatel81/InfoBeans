from threading import Thread, current_thread, Lock
import time
class Task:
  def __init__(self):
    self.lock = Lock()

  def m1(self):
    self.lock.acquire()
    for _ in range(5):
      print(f"{current_thread().name} executing m1().....")
      time.sleep(1)
    self.lock.release()
    
