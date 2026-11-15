'''
9. Write a Java program to create a class called "Employee" with a name, salary, and hire date attributes, and a method to calculate years of service.
'''
import datetime

class Employee:
  
  def __init__(self, name, salary, hire_year):
    self.name = name
    self.salary = salary
    self.hire_year = hire_year

  def calculate_year_of_service(self):
    return datetime.date.today().year - self.hire_year
    

e1 = Employee("Hariom", 50000, 2010)
print(f"year of service is : {e1.calculate_year_of_service()}")