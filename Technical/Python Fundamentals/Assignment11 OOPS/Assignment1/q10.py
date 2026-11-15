'''
Rectangle Area Calculator
Create a class Rectangle with fields: length, width.
Use setters to assign values. Add a method to calculate area.
'''

class Ractangle:
  def __init__(self):
    self.__length = 0
    self.__width = 0

  def set_length(self, length):
    self.__length = length

  def set_width(self, width):
    self.__width = width

  def calculate_area(self):
    return self.__length * self.__width

r1 = Ractangle()
r1.set_length(10)
r1.set_width(5)
print(f"Rectangle area is : {r1.calculate_area()}")