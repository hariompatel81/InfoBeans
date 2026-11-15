'''
Employee Record System
Create a class Employee with private fields: id, name, and salary.
Use setter methods to assign values. Add a method to display employee details.
'''

class Employee:

  def __init__(self,id, name, salary):
    self.__id = id 
    self.__name = name
    self.__salary = salary

  def display(self):
    print(f"{self.__id}\t{self.__name}\t{self.__salary}")

  def set_id(self, id):
    self.__id = id

  def set_name(self, name):
    self.__name = name

  def set_salary(self, salary):
    self.__salary = salary

emp1 = Employee(101,"Hariom",50000)
emp1.display()
emp1.set_id(1001)
emp1.display()
emp1.set_name("Shyam")
emp1.display()
emp1.set_salary(75000)
emp1.display()