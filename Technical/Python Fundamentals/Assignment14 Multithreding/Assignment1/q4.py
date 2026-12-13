'''
Q4. Identify the current thread

Create five threads and print:
- Thread name.
- Thread ID.
- Whether the thread is alive.
- Main thread name.
Use current_thread(), getName() alternatives where appropriate, ident, and is_alive().
'''
from threading import Thread, current_thread, get_ident, main_thread

class MyThread(Thread):
  def run(self):
    print(f"Thread Name...{current_thread().name}")
    print(f"Thread Id...{current_thread().name} : {current_thread().ident}")
    print(f"Thread alive...{current_thread().name} : {current_thread().is_alive()}")
    print(f"Main Thread Name...{current_thread().name} : {main_thread().name}")

t1 = MyThread()
t2 = MyThread()
t3 = MyThread()
t4 = MyThread()
t5 = MyThread()

t1.name = "First Thread"
t2.name = "Second Thread"
t3.name = "Third Thread"
t4.name = "Fourth Thread"
t5.name = "Fifth Thread"

t1.start()
t2.start()
t3.start()
t4.start()
t5.start()
