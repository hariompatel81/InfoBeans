'''
1. Employee Management System
Problem

Create an Employee class to manage employee details.

Requirements

Each employee should have:

employee id
name
department
salary
Functionalities
Display employee details
Increase salary by percentage
Count total employees created using a class variable

Create employee object from a string:

"101-Rahul-IT-50000"

using a class method.

Concepts Practiced
constructor
instance variables
class variables
class method
instance methods
'''

class Employee:

  __count = 0

  def __init__(self, emp_id, name, department, salary):
    self.__emp_id = emp_id
    self.__name = name
    self.__department = department
    self.__salary = salary
    Employee.__count += 1

  @classmethod
  def from_string(cls, str):
    emp_id, name, department, salary = str.split("-")
    return cls(int(emp_id), name, department, int(salary))

  @classmethod
  def get_count(cls):
    return cls.__count

  def display(self):
    print(f"ID : {self.__emp_id} Name : {self.__name} Department : {self.__department} Salary : {self.__salary}")

  def increase_salary(self, persent):
    self.__salary += self.__salary * persent / 100

# emp1
emp1 = Employee.from_string("101-Rahul-IT-50000")
emp1.display()
emp1.increase_salary(10)
emp1.display()
print(f"Number of Employee : {Employee.get_count()}")

#emp2
emp2 = Employee.from_string("102-Hariom-CS-75000")
emp2.display()
print(f"Number of Employee : {Employee.get_count()}")

#emp3
emp3 = Employee(103,"Shyam", "IT", 30000)
emp3.display()
print(f"Number of Employee : {Employee.get_count()}")

