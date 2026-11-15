'''
Circle Geometry
Create a class Circle with field radius.
Use a setter to assign radius. Add methods to compute area and circumference.
'''
import math
class Circle:
  def __init__(self):
    self.__radius = 0

  def set_radius(self, radius):
    self.__radius = radius

  def calculate_area(self):
    return math.pi * self.__radius * self.__radius

  def calculate_circumference(self):
    return 2 * math.pi * self.__radius

c1 = Circle()
c1.set_radius(3.5)
print(f"Circle area is : {c1.calculate_area():.2f}")
print(f"Circle circumference is {c1.calculate_circumference():.2f}")