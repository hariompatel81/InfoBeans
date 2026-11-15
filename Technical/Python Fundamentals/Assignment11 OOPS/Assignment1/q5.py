'''
Product Inventory
Create a class Product with fields: productId, name, quantity, price.
Use setters to assign values. Add a method to calculate total value (quantity * price).
'''

class Product:
  def __init__(self):
    self.__id = 0
    self.__name = None
    self.__quantity = None
    self.__price = 0

  def set_id(self, id):
    self.__id = id

  def set_name(self, name):
    self.__name = name

  def set_quantity(self, quantity):
    self.__quantity = quantity

  def set_price(self, price):
    self.__price = price

  def calculate_value(self):
    return self.__quantity * self.__price

p1 = Product()
p1.set_id(1)
p1.set_name("pen")
p1.set_price(10)
p1.set_quantity(100)
print(f"Total amount is : {p1.calculate_value()}")

