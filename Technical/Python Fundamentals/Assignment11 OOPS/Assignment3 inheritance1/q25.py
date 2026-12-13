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
  def __init__(self, customer_name, pickup_location, drop_location, distance):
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
  # def __init__(self, name, pick, drop, distance):
  #   super().__init__(name, pick, drop, distance)

  # def display(self):
  #   super().display()

  def calculate_fare(self):
    base_fare = 20
    rate_per_km = 8
    total_fare = base_fare + (rate_per_km * self._distance)
    print("-------------- Bike Ride ----------------")
    print(f"\nBase fare : {base_fare}\nTotal fare : {total_fare}")

class CabRide(Ride):
  # def __init__(self, name, pick, drop, distance):
  #   super().__init__(name, pick, drop, distance)

  # def display(self):
  #   super().display()

  def calculate_fare(self):
    base_fare = 50
    rate_per_km = 15
    total_fare = base_fare + (rate_per_km * self._distance)
    print("-------------- Car Ride ----------------")
    print(f"\nBase fare : {base_fare}\nTotal fare : {total_fare}")

class AutoRide(Ride):
  # def __init__(self, name, pick, drop, distance):
  #   super().__init__(name, pick, drop, distance)

  # def display(self):
  #   super().display()

  def calculate_fare(self):
    base_fare = 30
    rate_per_km = 10
    total_fare = base_fare + (rate_per_km * self._distance)
    print("-------------- Auto Ride ----------------")
    print(f"\nBase fare : {base_fare}\nTotal_fare : {total_fare}")

def main():
  print("Welcome to Ride booking application")
  print("1. Bick Ride")
  print("2. Car Ride")
  print("3. Auto Ride")
  print("4. Exit")
  while True:
    try:
      choice = int(input("Enter choice : "))
    except ValueError as e:
      print(e)
      continue
    
    match choice:
      case 1:
        name = input("Enter name :")
        pick = input("Enter pick :")
        drop = input("Enter drop :")
        dist = int(input("Enter dist :"))
        bick = BikeRide(name, pick, drop, dist)
        bick.display()
        bick.calculate_fare()

      case 2:
        name = input("Enter name :")
        pick = input("Enter pick :")
        drop = input("Enter drop :")
        dist = int(input("Enter dist :"))
        car = CabRide(name, pick, drop, dist)
        car.display()
        car.calculate_fare()

      case 3:
        name = input("Enter name :")
        pick = input("Enter pick :")
        drop = input("Enter drop :")
        dist = int(input("Enter dist :"))
        auto = AutoRide(name, pick, drop, dist)
        auto.display()
        auto.calculate_fare()

      case 4: 
        break
      
      case _:
        print("Invalide Input...")

if __name__ == '__main__':
  main()
