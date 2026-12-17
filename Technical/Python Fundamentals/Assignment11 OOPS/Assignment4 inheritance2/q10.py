'''
10. Loan Interest Calculator
Problem Statement

Banks offer different interest rates.

Create:

abstract class Loan

Child:

HomeLoan
CarLoan
EducationLoan
Formula

Interest=
100
P×R×T
'''
from abc import ABC, abstractmethod

class Loan(ABC):
  def __init__(self, principle, time):
    self.__principle = principle
    self.__time = time

  @property
  def principle(self):
    return self.__principle

  @property
  def time(self):
    return self.__time

  @abstractmethod
  def calc_interest(self):
    pass

class HomeLoan(Loan):
  def calc_interest(self):
    rate = 0.08
    return self.principle * rate * self.time
  
class CarLoan(Loan):
  def calc_interest(self):
    rate = 0.15
    return self.principle * rate * self.time
  
class EducationLoan(Loan):
  def calc_interest(self):
    rate = 0.03
    return self.principle * rate * self.time

def user_input():
  principle = int(input("Enter principle : "))
  time = int(input("Enter year(Time):"))
  return principle, time

p,t = user_input()
home = HomeLoan(p,t)
print(f"Interest in home : {home.calc_interest()}")

p,t = user_input()
car = CarLoan(p,t)
print(f"Interest in car : {car.calc_interest()}")

p,t = user_input()
edu = EducationLoan(p,t)
print(f"Interest in education : {edu.calc_interest()}")
