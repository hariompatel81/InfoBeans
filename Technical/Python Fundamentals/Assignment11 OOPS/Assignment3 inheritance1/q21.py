'''
21. Shape Area Calculator

Abstract class Shape.

Derived:

Circle
Rectangle
Triangle

Implement area calculation.
'''
from abc import ABC,abstractmethod
import math

class Shape(ABC):
  @abstractmethod
  def area(self):
    pass

class Circle(Shape):
  def area(self, radius):
    return math.pi * radius * radius

class Rectangle(Shape):
  def area(self, length, width):
    return length * width

class Triangle(Shape):
  def area(self, base, height):
    return 0.5 * base * height

c1 = Circle()
r1 = Rectangle()
t1 = Triangle()

print(f"Circle Area : {c1.area(3):.2f}")
print(f"Rectangle Area : {r1.area(4,3)}")
print(f"Triangle Area : {t1.area(5,6)}")
