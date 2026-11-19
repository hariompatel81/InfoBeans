'''
16. Train Reservation System
Problem

Design ticket reservation system.

Requirements

Train should contain:

train number
total seats
booked seats
Functionalities
Reserve seat
Cancel seat
Display available seats
'''

class Train:
  def __init__(self, train_number, total_seats, booked_seats):
    self.__train_number = train_number
    self.__total_seats = total_seats
    self.__booked_seats = booked_seats

  def reserve_seat(self, number_of_seats):
    if self.__booked_seats + number_of_seats <= self.__total_seats:
      self.__booked_seats += number_of_seats 
      print("Seats book successfully...")
    else:
      print(f"{number_of_seats} are not avalable...")

  def cancle_seat(self, number_of_seats):
    if self.__booked_seats - number_of_seats >= 0:
      self.__booked_seats -= number_of_seats
      print(f"Seats cancelled sucessfully...")
    else:
      print(f"{number_of_seats} are not avalable...")

  def display_available_seats(self):
    print(f"Available seats : {self.__total_seats - self.__booked_seats}")

t1 = Train(101, 50, 35)
t1.reserve_seat(5)
t1.cancle_seat(2)
t1.display_available_seats()