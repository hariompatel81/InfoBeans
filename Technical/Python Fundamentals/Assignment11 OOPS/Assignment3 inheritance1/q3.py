'''
3. Employee Management

Base class Employee.

Derived:

Developer
Tester
HR

Calculate salaries differently.
'''
class Employee:

  def __init__(self, name, working_days, per_day_salary):
    self._name = name
    self._working_days = working_days
    self._per_day_salary = per_day_salary

  def calc_salary(self):
    return self._working_days * self._per_day_salary
     
class Developer(Employee):

  def calc_salary(self):
    total = self._working_days * self._per_day_salary
    total += total * 0.20 
    return total

class Tester(Employee):

  def calc_salary(self):
    total = self._working_days * self._per_day_salary
    total += total * 0.10 
    return total

class HR(Employee):

  def calc_salary(self):
    total = self._working_days * self._per_day_salary
    total += total * 0.05 
    return total

d1 = Developer("Hariom Patel", 23, 5000)
print(d1.calc_salary())

t1 = Tester("Harshit", 29, 4000)
print(t1.calc_salary())

hr = HR("Kosiki", 30, 3000)
print(hr.calc_salary())