'''
4. Student Management

Base class Person.

Derived:

Student
Teacher

Add role-specific methods.
'''
class Person:
  def __init__(self, id, name, age):
    self._id = id
    self._name = name
    self._age = age

class Student(Person):
  def __init__(self, id, name, age, marks):
    super().__init__(id, name, age)
    self.__marks = marks

  def update_marks(self, marks):
    self.__marks = marks

  def display(self):
    print(f"Student ---> Id : {self._id} Name : {self._name} Age : {self._age} Marks : {self.__marks}")

class Teacher(Person):
  def __init__(self, id, name, age, salary):
    super().__init__(id, name, age)
    self.__salary = salary

  def increase_salary(self, hick):
    self.__salary += self.__salary * hick / 100

  def display(self):
    print(f"Teacher ---> Id : {self._id} Name : {self._name} Age : {self._age} Salary : {self.__salary}")

s1 = Student(1001, "Hariom Patel", 22, 85)
s1.display()
s1.update_marks(80)
s1.display()

t1 = Teacher(101, "Mr. pawan", 30, 100000)
t1.display()
t1.increase_salary(10)
t1.display()

