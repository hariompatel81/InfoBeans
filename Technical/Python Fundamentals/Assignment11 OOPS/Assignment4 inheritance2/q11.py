'''
11. Shape Drawing Application
Problem Statement

A drawing app supports multiple shapes.

Create abstract class Shape.

Child:

Circle
Rectangle
Triangle

Each implements:

draw()
area()
'''
from abc import ABC, abstractmethod
import math
class Shape(ABC):
  @abstractmethod
  def draw(self):
    pass

  @abstractmethod
  def area(self):
    pass

class Circle(Shape):
  def draw(self):
    print("Circle...")

  def area(self, radius):
    return math.pi * radius * radius

class Rectangle(Shape):
  def draw(self):
    print("Rectangle...")

  def area(self, length, width):
    return length * width

class Triangle(Shape):
  def draw(self):
    print("Triangle...")

  def area(self, base, height):
    return 0.5 * base * height

c1 = Circle()
c1.draw()
print(f"Circle area : {c1.area(3)}")

r1 = Rectangle()
r1.draw()
print(f"Ractangle area : {r1.area(4,5)}")

t1 = Triangle()
t1.draw()
print(f"Triangle area : {t1.area(3,4)}")
