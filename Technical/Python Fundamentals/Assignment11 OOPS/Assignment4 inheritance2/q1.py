'''
1. Employee Bonus Calculator
Problem Statement

A company gives bonuses differently based on employee type.

Create:

abstract class Employee
child classes:
Developer
Manager
Intern

Rules:

Developer → 20% bonus
Manager → 35% bonus
Intern → fixed ₹5000 bonus
Requirements

Methods:

calculate_bonus()
display_details()
Concepts
Abstract class
Method overriding
Business logic
'''
from abc import ABC, abstractmethod

class Employee(ABC):
  def __init__(self, emp_id, name, dob, phone_no, email, salary, emp_role, family_info, acc_no, aadhar, address):
    self.__emp_id = emp_id
    self.__name = name
    self.__dob = dob
    self.__phone_no = phone_no
    self.__email = email
    self.__salary = salary
    self.__emp_role = emp_role
    self.__family_info = family_info
    self.__acc_no = acc_no
    self.__aadhar = aadhar 
    self.__address = address

  @property
  def emp_id(self):
    return self.__emp_id

  @property
  def name(self):
    return self.__name

  @property
  def salary(self):
    return self.__salary
  
  def display(self):
    print(f"{"-"*10} Employee Details {"-"*10}")
    print(f"ID : {self.emp_id}")
    print(f"Name : {self.name}")
    print(f"Salary : {self.salary}")

  @abstractmethod
  def calculate_bonus(self):
    pass

class Developer(Employee):
  def calculate_bonus(self):
    return self.salary * 0.20

class Manager(Employee):
  def calculate_bonus(self):
    return self.salary * 0.30

class Intern(Employee):
  def calculate_bonus(self):
    return 5000
  
d1 = Developer(101, "Hariom Patel", "06-05-04", "8103401624", 'hp@gmail.com', 50000, 'Developer', {'Father':{'Name':'mukesh','phone_no':'8120470148'},'Mother':{'Name':'Mamta','phone_no':""}},'11111111', '2222222222',{'local':{},'proper':{}})
d1.display()
print(f"Developer Bonus : {d1.calculate_bonus()}")
  
m1 = Manager(101, "Hariom Patel", "06-05-04", "8103401624", 'hp@gmail.com', 100000, 'Developer', {'Father':{'Name':'mukesh','phone_no':'8120470148'},'Mother':{'Name':'Mamta','phone_no':""}},'11111111', '2222222222',{'local':{},'proper':{}})
m1.display()
print(f"Manager Bonus : {m1.calculate_bonus()}")
  
intern = Intern(101, "Hariom Patel", "06-05-04", "8103401624", 'hp@gmail.com', 20000, 'Developer', {'Father':{'Name':'mukesh','phone_no':'8120470148'},'Mother':{'Name':'Mamta','phone_no':""}},'11111111', '2222222222',{'local':{},'proper':{}})
intern.display()
print(f"Intern Bonus : {intern.calculate_bonus()}")

