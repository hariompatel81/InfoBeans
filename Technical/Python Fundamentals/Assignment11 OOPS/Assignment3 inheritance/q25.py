'''
25. Ride Booking App

Abstract:

Ride

Derived:

BikeRide
CabRide
AutoRide

Calculate fare.
'''
from abc import ABC, abstractmethod
class Ride(ABC):
  def __init__(self,customer_name, pickup_location, drop_location, distance):
    self._customer_name = customer_name
    self._pickup_location = pickup_location
    self._drop_location = drop_location
    self._distance = distance

  def display(self):
    print("============== RIDE BOOKING SYSTEM ================")
    print(f"\nCustomer name : {self._customer_name}\nPickup : {self._pickup_location}\nDrop : {self._drop_location}\nDistance : {self._distance}")

  @abstractmethod
  def calculate_fare(self):
    pass

class BikeRide(Ride):
  def __init__(self, name, pick, drop, distance):
    super().__init__(name, pick, drop, distance)

  def display(self):
    super().display()

  def calculate_fare(self):
    base_fare = 20
    rate_per_km = 8
    total_fare = base_fare + (rate_per_km * self._distance)
    print(f"\nBase fare : {base_fare}\nTotal fare : {total_fare}")

class CarRide(Ride):
  def __init__(self, name, pick, drop, distance):
    super().__init__(name, pick, drop, distance)

  def display(self):
    super().display()

  def calculate_fare(self):
    base_fare = 50
    rate_per_km = 15
    total_fare = base_fare + (rate_per_km * self._distance)
    print(f"\nBase fare : {base_fare}\nTotal fare : {total_fare}")

class AutoRide(Ride):
  pass