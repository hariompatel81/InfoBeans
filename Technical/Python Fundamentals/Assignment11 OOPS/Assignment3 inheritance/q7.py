'''
7. Shopping Cart System

Base:

Product

Derived:

Electronics
Grocery
Clothing

Apply discounts.

'''


class Product:
  def __init__(self, product_id, name, price):
    self._id = product_id
    self._name = name
    self._price = price

  def apply_discount(self):
    print("Discount applyed...")
    return self._price

  def display(self):
    print(f"Product Id : {self._id}")
    print(f"Product Name : {self._name}")
    print(f"Product Price : {self._price}")

class Electronics(Product):
  def apply_discount(self):
    discount = self._price * 0.10
    return self._price - discount

class Grocery(Product):
  def apply_discount(self):
    discount = self._price * 0.05
    return self._price - discount

class Clothing(Product):
  def apply_discount(self):
    discount = self._price * 0.15
    return self._price - discount

e1 = Electronics(101, "Laptop", 50000)
g1 = Grocery(102, "Rice", 1000)
c1 = Clothing(103, "Shirt", 2000)

products = [e1, g1, c1]

for product in products:
  product.display()
  print(f"Final Price : {product.apply_discount()}")
  print("-"*30)
