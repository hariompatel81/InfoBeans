'''
2. Delivery Charge Calculator
Problem Statement

A delivery company calculates delivery charges differently.

Create:

abstract class Delivery

Child classes:

BikeDelivery
TruckDelivery
DroneDelivery

Rules:

Bike → ₹5/km
Truck → ₹15/km
Drone → ₹20/km
Input Example

Distance = 10 km

Expected Output
Bike Delivery Charge = 50
Truck Delivery Charge = 150
'''
from abc import ABC, abstractmethod

class Delivery(ABC):
  def __init__(self, distance):
    self.__distance = distance

  @property
  def distance(self):
    return self.__distance

  @abstractmethod
  def calc_delivery_charge(self):
    pass

class BickDelivery(Delivery):
  def calc_delivery_charge(self):
    return self.distance * 5

class TruckDelivery(Delivery):
  def calc_delivery_charge(self):
    return self.distance * 15

class DroneDelivery(Delivery):
  def calc_delivery_charge(self):
    return self.distance * 20

b1 = BickDelivery(100)
print(f"Bick Delivery Charge : {b1.calc_delivery_charge()}")

t1 = TruckDelivery(100)
print(f"Truck Delivery Charge : {t1.calc_delivery_charge()}")

d1 = DroneDelivery(100)
print(f"Drone Delivery Charge : {d1.calc_delivery_charge()}")
