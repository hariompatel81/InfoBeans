'''
7. Cab Fare Calculator
Problem Statement

Cab fares differ based on ride type.

Create:

abstract class Ride

Child:

MiniRide
SedanRide
SUVRide

Rules:

Mini → ₹10/km
Sedan → ₹15/km
SUV → ₹20/km
'''
from abc import ABC, abstractmethod

class Ride(ABC):
  def __init__(self, distance):
    self.__distance = distance

  @property
  def distance(self):
    return self.__distance

  @abstractmethod
  def calc_fare(self):
    pass

class MiniRide(Ride):
  def calc_fare(self):
    return self.distance * 10

class SedanRide(Ride):
  def calc_fare(self):
    return self.distance * 15

class SUVRide(Ride):
  def calc_fare(self):
    return self.distance * 20

mini = MiniRide(50)
print(f"Mini ride fare : {mini.calc_fare()}")

sedan = SedanRide(50)
print(f"Sedan ride fare : {sedan.calc_fare()}")

suv = SUVRide(50)
print(f"SUV ride fare : {suv.calc_fare()}")

