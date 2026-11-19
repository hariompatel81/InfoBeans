'''
10. Company Department System
Problem

Create:

Department
Employee

classes.

Requirements

Each department:

has department name
stores employee objects
Functionalities
Add employee to department
Display all employees
Calculate total department salary
Concepts Practiced
object composition
object interaction
storing objects in lists
'''

class Department:
   
  def __init__(self, name):
    self.__name = name
    self.__emp = []

  def add_emp(self, emp):
    if emp not in self.__emp:
      self.__emp.append(emp)
    else:
      print("Employee already exist ...")

  def display(self):
    print(self.__name)
    for i in self.__emp:
      print(f"{i.get_id()} \t {i.get_name()} \t {i.get_salary()}")

  def total_department_salary(self):
    total = 0
    for i in self.__emp:
      total += i.get_salary()
    return total

class Employee:
  def __init__(self, id, name, salary):
    self.__id = id
    self.__name = name
    self.__salary = salary

  def get_id(self):
    return self.__id

  def get_name(self):
    return self.__name

  def get_salary(self):
    return self.__salary

e1 = Employee(101, "Hariom Patel", 75000)
e2 = Employee(102, "Hariom Pate", 75000)
e3 = Employee(103, "Hariom Pat", 75000)
e4 = Employee(104, "Hariom Pa", 75000)
e5 = Employee(105, "Hariom P", 75000)
d1 = Department("CSE")

d1.add_emp(e1)
d1.add_emp(e2)
d1.add_emp(e3)
d1.add_emp(e4)
d1.add_emp(e5)

d1.display()
print(f"Total department salary : {d1.total_department_salary()}")
