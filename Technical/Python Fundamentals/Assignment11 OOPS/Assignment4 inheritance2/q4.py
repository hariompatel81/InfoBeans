'''
4. Vehicle Parking Fee System
Problem Statement

Parking fees vary by vehicle type.

Create:

abstract class Vehicle

Child classes:

Bike
Car
Bus

Rules:

Bike → ₹10/hour
Car → ₹30/hour
Bus → ₹50/hour
'''
from abc import ABC, abstractmethod

class Vehicle(ABC):
  def __init__(self, hour=0):
    self.__hour = hour

  @property
  def hour(self):
    return self.__hour

  @hour.setter
  def hour(self, hour):
    self.__hour = hour

  @abstractmethod
  def calc_fee(self):
    pass

class Bick(Vehicle):
  def calc_fee(self):
    return self.hour * 10

class Car(Vehicle):
  def calc_fee(self):
    return self.hour * 30

class Bus(Vehicle):
  def calc_fee(self):
    return self.hour * 50

b1 = Bick()
b1.hour = int(input("Enter hour :"))
print(f"Bick parking fee : {b1.calc_fee()}")

c1 = Car()
c1.hour = int(input("Enter hour :"))
print(f"Car parking fee : {c1.calc_fee()}")

bus = Bus()
bus.hour = int(input("Enter hour :"))
print(f"Bus parking fee : {bus.calc_fee()}")
