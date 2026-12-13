'''
Q11. Multiple threads with one Lock

Create four threads that access a shared list.

Each thread should:
- Acquire a lock.
- Append 5 elements to the list.
- Release the lock.
Verify the final list length.
'''
from threading import Thread, Lock
l= []
lock = Lock()

def add_ele(start, end):
  global l, lock
  with lock:
    for i in range(start,end):
      l.append(i)

# creating thread
t1 = Thread(target=add_ele, args=[1,6], name="Thread 1")
t2 = Thread(target=add_ele, args=[6,11], name="Thread 2")
t3 = Thread(target=add_ele, args=[11,16], name="Thread 3")
t4 = Thread(target=add_ele, args=[16,21], name="Thread 4")

# starting thread
t1.start()
t2.start()
t3.start()
t4.start()

t1.join()
t2.join()
t3.join()
t4.join()

print(l)
print(f"Final Length : {len(l)}")

# another way
# l = []
# lock = Lock()

# def f1():
#   lock.acquire()
#   for i in range(1,6):
#     l.append(i)
#   lock.release()

# def f2():
#   lock.acquire()
#   for i in range(6,11):
#     l.append(i)
#   lock.release()

# def f3():
#   lock.acquire()
#   for i in range(11,16):
#     l.append(i)
#   lock.release()

# def f4():
#   lock.acquire()
#   for i in range(16,21):
#     l.append(i)
#   lock.release()

# t1 = Thread(target=f1)
# t2 = Thread(target=f2)
# t3 = Thread(target=f3)
# t4 = Thread(target=f4)

# t1.start()
# t2.start()
# t3.start()
# t4.start()

# t1.join()
# t2.join()
# t3.join()
# t4.join()

# print(l)
# print(f"Final length : {len(l)}")
