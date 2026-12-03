from threading import Thread, current_thread, Lock
import time

class A:
  def __init__(self):
    self.lock = Lock()

  def m1(self, b_obj):
    self.lock.acquire()
    print(f"method 1 called...{current_thread().name}")
    for _ in range(5):
      time.sleep(1)
      print(f"Hii....")
    b_obj.m2(self)
    self.lock.release()

class B:
  def __init__(self):
    self.lock = Lock()

  def m2(self, a_obj):
    self.lock.acquire()
    print(f"method 2 called...{current_thread().name}")
    for _ in range(5):
      time.sleep(1)
      print("Hello....")
      a_obj.m1(self)
    self.lock.release()

a_obj = A()
b_obj = B()
thread1 = Thread(target=a_obj.m1,args=(b_obj))
thread2 = Thread(target=b_obj.m2,args=(a_obj))
thread1.start()
thread2.start()
