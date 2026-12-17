'''
5. Online Shopping Discount System
Problem Statement

Different customer types receive different discounts.

Create:

abstract class Customer

Child:

RegularCustomer
PremiumCustomer
VIPCustomer

Rules:

Regular → 5%
Premium → 10%
VIP → 20%
'''
from abc import ABC, abstractmethod

class Customer(ABC):
  def __init__(self, amount):
    self.__bill_amount = amount

  @property
  def bill_amount(self):
    return self.__bill_amount
  
  @abstractmethod
  def calc_discount(self):
    pass

class RegularCustomer(Customer):
  def calc_discount(self):
    return self.bill_amount * 0.05

class PremiumCustomer(Customer):
  def calc_discount(self):
    return self.bill_amount * 0.10

class VIPCustomer(Customer):
  def calc_discount(self):
    return self.bill_amount * 0.15

rc = RegularCustomer(1000)
print(f"Regular customer get discount of {rc.calc_discount()} on the amount of {rc.bill_amount}")

pc = PremiumCustomer(1000)
print(f"Premium customer get discount of {pc.calc_discount()} on the amount of {pc.bill_amount}")

vip = VIPCustomer(1000)
print(f"VIP customer get discount of {vip.calc_discount()} on the amount of {vip.bill_amount}")
