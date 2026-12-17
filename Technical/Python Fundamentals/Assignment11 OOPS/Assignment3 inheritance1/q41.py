'''
PART 5 — Advanced OOP Design Problems
41. Cab Booking Application

Features:

User booking
Driver assignment
Fare calculation

Use:

inheritance
abstraction
polymorphism
'''
from abc import ABC, abstractmethod

class User:
  def __init__(self, user_id, name):
    self.user_id = user_id
    self.name = name

class Driver(User):
  def __init__(self, driver_id, name, is_available):
    super().__init__(driver_id, name)
    self.is_available = is_available

class Ride(ABC):
  def __init__(self, pickup, drop, distance):
    self.pickup = pickup
    self.drop = drop
    self.distance = distance

class BickRide(Ride):
  def __init__(self, driver_id, name, is_available, pickup, drop, distance):
    super().__init__(driver_id, name, is_available)

  def cab_booking(self):
    print("Cab Booked...")

  def driver_assignment(self):
    print("Driver assigned...")

  def fare_calculation(self):
    print("fare calculation...")

class CabRide(Ride):
  pass

