'''
Q13. Demonstrate Deadlock

Create two locks:
lock1 = Lock()lock2 = Lock()

Create two threads:
- Thread 1 acquires lock1 and then tries to acquire lock2.
- Thread 2 acquires lock2 and then tries to acquire lock1.
Observe the deadlock. Then fix it by acquiring locks in a consistent order.
'''
# from threading import Thread, Lock,current_thread
# import time
# lock1 = Lock()
# lock2 = Lock()

# def f1():
#   with lock1:
#     print(f"Hiii...{current_thread().name}")
#     time.sleep(1)
#     with lock2:
#       print(f"hello...{current_thread().name}")

# def f2():
#   with lock2:
#     print(f"Hello...{current_thread().name}")
#     time.sleep(1)
#     with lock1:
#       print(f"hello...{current_thread().name}")

# t1 = Thread(target=f1,name="First Thread")
# t2 = Thread(target=f2,name="Secound Thread")

# t1.start()
# t2.start()

# t1.join()
# t2.join()

# print("Done")

# fix deadlock 
from threading import Thread, Lock,current_thread
import time
lock1 = Lock()
lock2 = Lock()

def f1():
  with lock1:
    print(f"Hiii...{current_thread().name}")
    time.sleep(1)
    with lock2:
      print(f"hello...{current_thread().name}")

def f2():
  with lock1:
    print(f"Hello...{current_thread().name}")
    time.sleep(1)
    with lock2:
      print(f"hello...{current_thread().name}")

t1 = Thread(target=f1,name="First Thread")
t2 = Thread(target=f2,name="Secound Thread")

t1.start()
t2.start()

t1.join()
t2.join()

print("Done")