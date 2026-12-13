'''
36. Payment Interface

Methods:

pay()

Implement:

PayPal
Stripe
Razorpay
'''
from abc import ABC, abstractmethod

class Payment(ABC):
  @abstractmethod
  def pay(self):
    pass

class PayPal(Payment):
  def pay(self):
    print("payment by paypal...")

class Stripe(Payment):
  def pay(self):
    print("payment by stripe...")

class Razorpay(Payment):
  def pay(self):
    print("payment by razorpay...")

pp = PayPal()
pp.pay()

s = Stripe()
s.pay()

r = Razorpay()
r.pay()
