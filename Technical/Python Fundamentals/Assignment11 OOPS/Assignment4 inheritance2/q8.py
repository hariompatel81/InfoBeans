'''
8. Salary Tax Calculator
Problem Statement

Tax calculation differs by employee category.

Create:

abstract class TaxPayer

Child:

GovernmentEmployee
PrivateEmployee
Freelancer
'''
from abc import ABC, abstractmethod

class TaxPayer(ABC):
  def __init__(self, salary):
    self.__salary = salary

  @property
  def salary(self):
    return self.__salary

  @abstractmethod
  def calc_tax(self):
    pass

class GovermentEmployee(TaxPayer):
  def calc_tax(self):
    return self.salary * 0.10

class PrivateEmployee(TaxPayer):
  def calc_tax(self):
    return self.salary * 0.30

class FreeLancer(TaxPayer):
  def calc_tax(self):
    return self.salary * 0.18

gov_emp = GovermentEmployee(50000)
print(f"Government emplyee tax : {gov_emp.calc_tax()}")

private_emp = PrivateEmployee(50000)
print(f"Private employee tax : {private_emp.calc_tax()}")

free_lancer = FreeLancer(50000)
print(f"Free lancer tax : {free_lancer.calc_tax()}")
