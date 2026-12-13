'''
22. Payment Gateway

Abstract class Payment.

Derived:

CreditCard
UPI
Wallet

Implement payment processing.
'''

from abc import ABC, abstractmethod
class Payment(ABC):
  @abstractmethod
  def payment_processing(self):
    pass

class CreditCard(Payment):
  def payment_processing(self, amount):
    print(f"Creditcard Payment of {amount} processing...")
    
class UPI(Payment):
  def payment_processing(self, amount):
    print(f"UPI Payment of {amount} processing...")

class Wallet(Payment):
  def payment_processing(self, amount):
    print(f"Wallet Payment of {amount} processing...")

cc1 = CreditCard()
upi1 = UPI()
w1 = Wallet()

cc1.payment_processing(10)
upi1.payment_processing(10)
w1.payment_processing(10)
