'''
24. ATM System

Abstract:

ATM

Derived:

SBIATM
HDFCATM

Implement banking operations.
'''
from abc import ABC, abstractmethod
class ATM(ABC):
  @abstractmethod
  def deposit(self, amount):
    pass

class SBIATM(ATM):
  def deposit(self, amount):
    print(f"{amount} deposit...")

class HDFCATM(ATM):
  def deposit(self, amount):
    print(f"{amount} deposit...")

sbi = SBIATM()
sbi.deposit(500)
hdfc = HDFCATM()
hdfc.deposit(1000)
