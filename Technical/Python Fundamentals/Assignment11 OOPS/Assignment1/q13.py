'''
3. Write a Java program to create a class called "Rectangle" with width and height attributes. Calculate the area and perimeter of the rectangle.
'''

class Rectangle:
  def __init__(self, width, height):
    self.__width = width
    self.__height = height

  def area(self):
    return self.__height * self.__width

  def perimeter(self):
    return 2 * (self.__height + self.__width)

r1 = Rectangle(10,20)
print(f"Ractangle area is : {r1.area()}")
print(f"Ractangle perimeter is : {r1.perimeter()}")
