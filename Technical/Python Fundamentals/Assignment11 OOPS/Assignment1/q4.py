'''
Car Info Manager
Create a class Car with fields: brand, model, and year.
Use setters to assign values. Create a method to print full car info.
'''

class Car:
  def __init__(self):
    self.__brand = None
    self.__model = None
    self.__year = 0

  def set_brand(self, brand):
    self.__brand = brand

  def set_model(self, name):
    self.__model = name

  def set_year(self, year):
    self.__year = year

  def display(self):
    print(f"{self.__brand}\t{self.__model}\t{self.__year}")

c1 = Car()
# c1.display()
c1.set_brand("Tata Neno")
c1.set_model("m1")
c1.set_year(2010)
c1.display()

