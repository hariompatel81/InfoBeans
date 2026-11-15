'''
Book Library
Create a class Book with fields: title, author, and price.
Use setters to assign values and a method to print book details.
'''
class Book:
  def __init__(self, title, auther, price):
    self.__title = title
    self.__auther = auther
    self.__price = price

  def display(self):
    print(f"{self.__title} \t {self.__auther} \t {self.__price}")

  def set_title(self, title):
    self.__title = title

  def set_auther(self, auther):
    self.__auther = auther

  def set_price(self, price):
    self.__price = price

b1 = Book("Atomick Habbits","Hariom Patel",350)
b1.display()
b1.set_title("Rich Ded Poor Ded")
b1.display()
b1.set_auther("Shyam Choudhary")
b1.display()
b1.set_price(250)
b1.display()
