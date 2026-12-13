'''
31. Drawable Interface

Interface:

draw()

Implement:

Circle
Rectangle
Line
'''
from abc import ABC, abstractmethod
class Interface(ABC):
  @abstractmethod
  def draw(self):
    pass

class Circle(Interface):
  def draw(self):
    print("Circle draw...")

class Rectangle(Interface):
  def draw(self):
    print("Rectangle draw...")

class Line(Interface):
  def draw(self):
    print("Line draw...")

c1 = Circle()
c1.draw()
r1 = Rectangle()
r1.draw()
l1 = Line()
l1.draw()
