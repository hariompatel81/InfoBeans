'''
8. Inventory Management System
Problem

Create product inventory software.

Requirements

Each product should contain:

product id
product name
quantity
price
Functionalities
Add stock
Reduce stock after purchase
Prevent negative stock
Calculate inventory value
Concepts Practiced
arithmetic inside classes
validations
inventory logic
'''
class Product:

  def __init__(self, product_id, product_name, quantity, price):
    self.__product_id = product_id
    self.__product_name = product_name
    self.__quantity = quantity
    self.__price = price

  def get_quantity(self):
    return self.__quantity

  def get_price(self):
    return self.__price

  def set_quantity(self, quantity):
    self.__quantity = quantity


class Inventry:

  def __init__(self):
    self.__inventry = []

  def add_stock(self, p1, quantity=0):
    if p1 in self.__inventry:
      if quantity >= 0:
        p1.set_quantity(p1.get_quantity() + quantity)
        
      else:
        print("Quantity greater than 0")
    else:
      self.__inventry.append(p1)

  def purchase(self, p1, quantity):
    if quantity < 0:
      print("Quantity must be greater than 0 ...")

    elif p1 in self.__inventry:
      if p1.get_quantity() - quantity >= 0:
        p1.set_quantity(p1.get_quantity() - quantity)
      else:
        print(f"quantity not available...")

    else:
      print("product not available in quantity...")

  def calculate_total_value(self):
    total = 0
    for i in self.__inventry:
      total += i.get_quantity() * i.get_price()

p1 = Product(101, "pen", 10, 10)
p2 = Product(102, "pencile", 20, 5)

i1 = Inventry()
i1.add_stock(p1)
i1.add_stock(p2)

i1.purchase(p1, 5)
i1.calculate_total_value()
 