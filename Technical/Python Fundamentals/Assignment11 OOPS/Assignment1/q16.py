'''
6. Write a Java program to create a class called "Employee" with a name, job title, and salary attributes, and methods to calculate and update salary.
'''

class Employee:
  def __init__(self, name, job_title, salary):
    self.__name = name
    self.__job_title = job_title
    self.__salary = salary

  def calculate_salary(self, salary, hick_persent):
    return self.__salary + (self.__salary * 0.10)

  def update_salary(self, salary):
    self.__salary = salary

  def get_salary(self):
    return self.__salary

  def display(self):
    print(f"{self.__name}\t{self.__job_title}\t{self.__salary}")

e1 = Employee("Hariom Patel", "Software Engineer", 50000)
e1.display()
e1.update_salary(75000)
print(f"Updated salary : {e1.get_salary()}")
updated_salary = e1.calculate_salary(e1.get_salary(),10)
e1.update_salary(updated_salary)
print(f"After 10% increament : {e1.get_salary()}")
e1.display()