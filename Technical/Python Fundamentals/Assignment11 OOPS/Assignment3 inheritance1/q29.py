'''
29. Employee Attendance

Abstract:

Employee

Derived:

FullTimeEmployee
PartTimeEmployee

Calculate working hours.
'''
from abc import ABC, abstractmethod
class Employee(ABC):
  def __init__(self, emp_id, name, check_in, check_out):
    self.emp_id = emp_id
    self.name = name
    self.check_in = check_in
    self.check_out = check_out

  @abstractmethod
  def calculate_working_hours(self):
    pass

  @abstractmethod
  def calculate_salary(self):
    pass

  def display_details(self):
    print(f"Employee ID : {self.emp_id}\nEmployee Name : {self.name}\nCheck In : {self.check_in}\nCheck Out : {self.check_out}")

class FullTimeEmployee(Employee):
  def calculate_working_hours(self):
    return self.check_out - self.check_in  

  def calculate_salary(self):
    return self.calculate_working_hours() * 100

class PartTimeEmployee(Employee):
  def calculate_working_hours(self):
    return self.check_out - self.check_in  

  def calculate_salary(self):
    return self.calculate_working_hours() * 50

f1 = FullTimeEmployee(101, "Hariom", 9, 18)
p1 = PartTimeEmployee(101, "sdfsd", 9, 12)

f1.display_details()
print(f"Salary : {f1.calculate_salary()}")

print("\n")

p1.display_details()
print(f"Salary : {p1.calculate_salary()}")
