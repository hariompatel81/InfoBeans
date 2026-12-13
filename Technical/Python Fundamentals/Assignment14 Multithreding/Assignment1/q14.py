'''
Q14. Thread-safe ticket booking

Create a TicketBooking class.
- Total available tickets = 10.
- Create 20 customer threads.
- Each customer attempts to book one ticket.
- Only 10 customers should successfully book tickets.
Use Lock.
'''
from threading import Thread, Lock, current_thread

class TicketBooking:
  def __init__(self):
    self.ticket = 10
    self.lock = Lock()

  def bookticket(self):
    with self.lock:
      if self.ticket > 0:
        print(f"Ticket Booked by ...{current_thread().name}")
        self.ticket -= 1
      else:
        print("Ticket not avalible...")

obj1 = TicketBooking()
# t1 = Thread(target=obj1.bookticket)
# t2 = Thread(target=obj1.bookticket)
# t3 = Thread(target=obj1.bookticket)
# t4 = Thread(target=obj1.bookticket)
# t5 = Thread(target=obj1.bookticket)
# t6 = Thread(target=obj1.bookticket)
# t7 = Thread(target=obj1.bookticket)
# t8 = Thread(target=obj1.bookticket)
# t9 = Thread(target=obj1.bookticket)
# t10 = Thread(target=obj1.bookticket)
# t11 = Thread(target=obj1.bookticket)
# t12 = Thread(target=obj1.bookticket)
# t13 = Thread(target=obj1.bookticket)
# t14 = Thread(target=obj1.bookticket)
# t15 = Thread(target=obj1.bookticket)
# t16 = Thread(target=obj1.bookticket)
# t17 = Thread(target=obj1.bookticket)
# t18 = Thread(target=obj1.bookticket)
# t19 = Thread(target=obj1.bookticket)
# t20 = Thread(target=obj1.bookticket)

# t1.start()
# t2.start()
# t3.start()
# t4.start()
# t5.start()
# t6.start()
# t7.start()
# t8.start()
# t9.start()
# t10.start()
# t11.start()
# t12.start()
# t13.start()
# t14.start()
# t15.start()
# t16.start()
# t17.start()
# t18.start()
# t19.start()
# t20.start()

threads = [Thread(target=obj1.bookticket, name=f"Thread {i}") for i in range(1,21)]

for t in threads:
  t.start()

for t in threads:
  t.join()

print(f"\nFinal available tickets : {obj1.ticket}")