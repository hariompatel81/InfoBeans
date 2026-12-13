'''
Q16. Producer-Consumer Problem

Create two threads:
- Producer generates numbers from 1 to 10.
- Consumer consumes the generated numbers.
Use queue.Queue for thread-safe communication.
'''
# from threading import Thread, Lock, current_thread

# class Operation(Thread):
#   def producer(self):
#     for i in range(1,11):
#       print(i)

#   def consumer(self):
#     pass

import time
from queue import Queue
from threading import Thread, current_thread


class Operation:

  def __init__(self):
    # Queue handles thread-safe locking automatically
    self.q = Queue()

  def producer(self):
    for i in range(1, 11):
      print(f"[{current_thread().name}] Producing: {i}")
      self.q.put(i)  # Safely add item to the queue
      time.sleep(0.2)  # Simulate work

    # Signal to the consumer that production is done
    self.q.put(None)

  def consumer(self):
    while True:
      # Blocks and waits until an item is available in the queue
      item = self.q.get()

      # Check for the stop signal
      if item is None:
        self.q.task_done()
        break

      print(f"[{current_thread().name}] Consuming: {item}")
      self.q.task_done()  # Mark the item as processed
      time.sleep(0.3)  # Simulate processing time


# 1. Create an instance of the shared Operation class
op = Operation()

# 2. Create two separate threads targeting the bound methods
t1 = Thread(target=op.producer, name="ProducerThread")
t2 = Thread(target=op.consumer, name="ConsumerThread")

# 3. Start both threads
t1.start()
t2.start()

# 4. Wait for both threads to finish before exiting the main program
t1.join()
t2.join()
print("All items produced and consumed.")
