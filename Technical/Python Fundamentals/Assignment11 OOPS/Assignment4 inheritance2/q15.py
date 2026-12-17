'''
15. Payment Processing System
Problem Statement

Payment methods process payments differently.

Create:

abstract class Payment

Child:

CreditCard
DebitCard
UPI
'''
from abc import ABC, abstractmethod

class Payment(ABC):
  @abstractmethod
  def pay(self):
    pass

class CreditCard(Payment):
  def pay(self):
    print("Payment by credit card...")

class DebitCard(Payment):
  def pay(self):
    print("Payment by debit card...")

class UPI(Payment):
  def pay(self):
    print("Payment by upi...")

credit_card = CreditCard()
credit_card.pay()

debit_card = DebitCard()
debit_card.pay()

upi = UPI()
upi.pay()

