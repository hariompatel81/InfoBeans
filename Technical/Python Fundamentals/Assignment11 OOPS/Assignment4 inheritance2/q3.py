'''
3. Electricity Bill Generator
Problem Statement

Electricity bills are calculated differently for:

Residential users
Commercial users
Industrial users

Create abstract class ElectricityBill.

Rules

Residential:

Bill=Units×5

Commercial:

Bill=Units×8

Industrial:

Bill=Units×12

Concepts
Runtime polymorphism
Real-world billing logic
'''
from abc import ABC, abstractmethod

class ElectricityBill(ABC):
  def __init__(self, unit=0):
    self.__unit = unit

  @property
  def unit(self):
    return self.__unit

  @unit.setter
  def unit(self, unit):
    self.__unit = unit

  @abstractmethod
  def calc_bill(self):
    pass

class ResidentialUser(ElectricityBill):
  def calc_bill(self):
    while True:
      try:
        self.unit = int(input("Enter unit : "))
        break
      except ValueError as e:
        print("Only Whole numbers allowed")
    return self.unit * 5

class CommercialUser(ElectricityBill):
  def calc_bill(self):
    while True:
      try:
        self.unit = int(input("Enter unit : "))
        break
      except ValueError as e:
        print("Only Whole numbers allowed")
    return self.unit * 8

class IndustrialUser(ElectricityBill):
  def calc_bill(self):
    while True:
      try:
        self.unit = int(input("Enter unit : "))
        break
      except ValueError as e:
        print("Only Whole numbers allowed")
    return self.unit * 12

r1 = ResidentialUser()
print(f"Recidential User Bill : {r1.calc_bill()}")

c1 = CommercialUser()
print(f"Commercial User Bill : {c1.calc_bill()}")

i1 = IndustrialUser()
print(f"Industrial User Bill : {i1.calc_bill()}")
