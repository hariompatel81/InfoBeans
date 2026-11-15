'''
4. Write a Java program to create a class called "Circle" with a radius attribute. You can access and modify this attribute. Calculate the area and circumference of the circle.
'''
import math
class Circle:
  def __init__(self, radius):
    self.__radius = radius

  def set_radius(self, radius):
    self.__radius = radius

  def get_radius(self):
    return self.__radius

  def calculate_area(self):
    return math.pi * self.__radius * self.__radius

  def calculate_circumference(self):
    return 2 * math.pi * self.__radius

c1 = Circle(5.5)
print(f"Circle radius : {c1.get_radius()}")
c1.set_radius(3.5)
print(f"Circle radius : {c1.get_radius():.2f}")
print(f"Circle area : {c1.calculate_area():.2f}")
print(f"Circle circumference : {c1.calculate_circumference():.2f}")

