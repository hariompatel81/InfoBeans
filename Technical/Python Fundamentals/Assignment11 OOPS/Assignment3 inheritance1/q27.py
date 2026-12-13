'''
27. Transport Fare System

Abstract:

Transport

Derived:

Train
Flight
Bus

Implement ticket pricing.
'''
from abc import ABC, abstractmethod
from datetime import datetime

class Transport(ABC):
  def __init__(self, name, source, destination, distance, travel_date=datetime.today()):
    self.name = name
    self.source = source
    self.destination = destination 
    self.distance = distance
    self.travel_date = travel_date

  def display_ticket(self):
    print(f"Passenger Name : {self.name}\nSource : {self.source}\nDestination : {self.destination}\nDistance : {self.distance}\nTravel Date : {self.travel_date}")
    print(f"Final Bill : {self.calculate_fare()}")

  @abstractmethod
  def calculate_fare(self):
    pass

class Train(Transport):

  def calculate_fare(self):
    base_fare = 200
    rate_per_km = 50
    return (self.distance * rate_per_km) + base_fare 
  
class Flight(Transport):

  def calculate_fare(self):
    base_fare = 500
    rate_per_km = 100
    return (self.distance * rate_per_km) + base_fare 

class Bus(Transport):

  def calculate_fare(self):
    base_fare = 100
    rate_per_km = 25
    return (self.distance * rate_per_km) + base_fare 

def main():
  print("Welcome to Transport application")
  print("1. Train")
  print("2. Flight")
  print("3. Bus")
  print("4. Exit")

  while True:
    try:
      choice = int(input("Enter choice : "))
    except ValueError as e:
      print(e)
      continue
    
    match choice:
      case 1:
        print("Train")
        name = input("Enter name :")
        source = input("Enter source :")
        destination = input("Enter destination :")
        dist = int(input("Enter dist :"))
   
        t1 = Train(name, source, destination, dist)
        t1.display_ticket()

      case 2:
        print("Flight")
        name = input("Enter name :")
        source = input("Enter source :")
        destination = input("Enter destination :")
        dist = int(input("Enter dist :"))

        f1 = Flight(name, source, destination, dist)
        f1.display_ticket()

      case 3:
        print("Bus")
        name = input("Enter name :")
        source = input("Enter source :")
        destination = input("Enter destination :")
        dist = int(input("Enter dist :"))

        b1 = Bus(name, source, destination, dist)

        b1.display_ticket()

      case 4: 
        break
      
      case _:
        print("Invalide Input...")

if __name__ == '__main__':
  main()
