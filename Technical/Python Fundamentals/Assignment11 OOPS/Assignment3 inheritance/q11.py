'''
11. Company Hierarchy
Person
Employee(Person)
Manager(Employee)

Display company hierarchy.
'''
class Person:
  def __init__(self,id, name, age):
    self._id = id
    self._name = name
    self._age = age

  def display_person_details(self):
    print(f"Id : {self._id}\nName : {self._name}\nAge : {self._age}")

class Employee(Person):
  def __init__(self, id, name, age, salary):
    super().__init__(id, name, age)
    self._salary = salary

  def display_employee_details(self):
    super().display_person_details()
    print(f"Salary : {self._salary}")

class Manager(Employee):
  def __init__(self, id, name, age, salary, department, team_size):
    super().__init__(id, name, age, salary)
    self._department = department 
    self._team_size = team_size

  def display_manager_details(self):
    super().display_employee_details()
    print(f"Department : {self._department}\nTeam Size : {self._team_size}")

p1 = Person(100, "Sujal", 20)
p1.display_person_details()
e1 = Employee(101, "Hariom", 22, 50000)
e1.display_employee_details()
m1 = Manager(102, "Kashish", 30, 85000, "IT", 25)
m1.display_manager_details()    