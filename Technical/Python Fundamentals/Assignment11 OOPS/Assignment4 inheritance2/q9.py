'''
9. Food Billing System
Problem Statement

Restaurants apply different GST percentages.

Create:

abstract class FoodItem

Child:

VegFood
NonVegFood
Beverage

Rules:

Veg → 5%
NonVeg → 12%
Beverage → 18%
'''
from abc import ABC, abstractmethod

class FoodItem(ABC):
  def __init__(self, amount):
    self.__amount = amount

  @property
  def amount(self):
    return self.__amount

  @abstractmethod
  def calc_gst(self):
    pass

class VagFood(FoodItem):
  def calc_gst(self):
    return self.amount * 0.05

class NonVag(FoodItem):
  def calc_gst(self):
    return self.amount * 0.12

class Beverage(FoodItem):
  def calc_gst(self):
    return self.amount * 0.18

vag = VagFood(1000)
print(f"Vag food gst : {vag.calc_gst()}")

nonvag = NonVag(1000)
print(f"Nonvag food gst : {vag.calc_gst()}")

beverage = Beverage(1000)
print(f"Beverage food gst : {beverage.calc_gst()}")

