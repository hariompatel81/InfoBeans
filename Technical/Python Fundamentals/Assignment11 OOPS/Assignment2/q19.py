'''
19. Flight Reservation System
Problem

Create airline reservation software.

Requirements

Flight should contain:

flight number
total seats
booked seats
Functionalities
Book ticket
Cancel ticket
Prevent overbooking
'''
class Flight:
  def __init__(self, fl_number, total_seats, booked_seats):
    self.__flight_number = fl_number
    self.__total_seats = total_seats
    self.__booked_seats = booked_seats

  def book_ticket(self, number_of_ticket):
    if number_of_ticket <= 0:
      print(f"Number of tocket must be grater than 0...")
    if self.__booked_seats + number_of_ticket <= self.__total_seats:
      self.__booked_seats += number_of_ticket
      print("Ticket booked successfully...")
    else:
      print(f"{number_of_ticket} ticket not available...")

  def cancle_ticket(self, number_of_ticket):
    if number_of_ticket <= 0:
      print(f"Number of tocket must be grater than 0...")
    elif self.__booked_seats - number_of_ticket >= 0:
      self.__booked_seats -= number_of_ticket
      print("Ticket cancle successfully...")
    else:
      print(f"Invalid Input...")

f1 = Flight(101, 50, 10)
f1.book_ticket(20)
f1.cancle_ticket(2)
  