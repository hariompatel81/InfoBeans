'''
10. Movie Ticket Booking

Parent:

Ticket

Derived:

GoldTicket
PlatinumTicket
VIPTicket

Apply pricing logic.
'''
class Ticket:
  def __init__(self, ticket_id, movie_name, base_price, seat_number):
    self._ticket_id = ticket_id
    self._movie_name = movie_name
    self._base_price = base_price
    self._seat_number = seat_number 

  def calculate_price(self):
    return self._base_price

  def display_details(self):
    print(f"Ticket Id : {self._ticket_id} Movie Name : {self._movie_name} Base Price : {self._base_price} Seat Number : {self._seat_number}")

class GoldTicket(Ticket):
  def calculate_price(self):
    return self._base_price + (self._base_price * 0.10)
class PlatinumTicket(Ticket):
  def calculate_price(self):
    return self._base_price + (self._base_price * 0.20)

class VIPTicket(Ticket):
  def calculate_price(self):
    return self._base_price + (self._base_price * 0.30)


gt = GoldTicket(101, "Dhurandhar", 800, 1)
pt = PlatinumTicket(102, "Dhurandhar", 800, 2)
vip = VIPTicket(103, "Dhurandhar", 800, 2)

print(f"Gold Ticket : {gt.calculate_price()}")
print(f"Platinum Ticket : {pt.calculate_price()}")
print(f"VIP Ticket : {vip.calculate_price()}")

tickets = [gt, pt, vip]
total = 0
for item in tickets:
  total += item.calculate_price()

print(f"Total revenue is : {total}")