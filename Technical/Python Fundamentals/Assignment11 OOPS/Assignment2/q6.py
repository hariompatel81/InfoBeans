'''
6. Movie Ticket Booking System
Problem

Create a movie booking system.

Requirements

Each movie should have:

movie name
total seats
available seats
Functionalities
Book tickets
Cancel tickets
Prevent overbooking
Display seat availability
Concepts Practiced
state updates
validations
object behavior
'''

class Movie:
  def __init__(self, name, total_seats, available_seats):
    self.__name = name
    self.__total_seats = total_seats
    self.__available_seats = available_seats

  def get_available_seats(self):
    return self.__available_seats

  def book_tickets(self, seats):
    if seats <= self.__available_seats:
      self.__available_seats -= seats
      print("Seats book successfully...")
    elif seats < 0:
      print("Seats must be greater than 0...")
    else:
      print(f"Only {self.__available_seats} seats available...")

  def cancle_tickets(self, seats):
    if seats < self.__total_seats:
      if self.__available_seats + seats <= self.__total_seats:
        self.__available_seats += seats
      else:
        print("Invalid input")
    else:
      print("Invalid input")


m1 = Movie("Dhurandhar", 50, 40)
print(f"Available seats : {m1.get_available_seats()}")
m1.book_tickets(30)
m1.book_tickets(20)
m1.cancle_tickets(10)
m1.book_tickets(20)

