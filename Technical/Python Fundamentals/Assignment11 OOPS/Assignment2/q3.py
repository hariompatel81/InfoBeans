'''
3. Online Shopping Cart
Problem
Create a shopping cart system.
Requirements
A cart should:
store customer name
maintain list of products
maintain total bill
Functionalities
Add product
Remove product
Calculate final amount
Apply discount using static method
Track total carts created
Concepts Practiced
list inside object
object interaction
static method
class variable
'''

class Product:
  def __init__(self, product_id, name, price):
    self.__product_id = product_id
    self.__name = name
    self.__price = price

  def get_product_id(self):
    return self.__product_id

  def get_product_name(self):
    return self.__name

  def get_product_price(self):
    return self.__price

class Cart:
  __counter = 0
  def __init__(self, name):
    self.__name = name
    self.__products = []
    self.__total_bill = 0
    Cart.__counter += 1

  def add_product(self, product):
    self.__products.append(product)

  def remove_product(self, product):
    if product in self.__products:
      self.__products.remove(product)
      print("Product removed successfully...")
    else :
      print("Product not found...")

  def calculate_totla_amount(self):
    total = 0
    for product in self.__products:
      total += product.get_product_price() 
    return Cart.apply_discount(total)
  
  @classmethod
  def cart_count(cls):
    return cls.__counter
  
  @staticmethod
  def apply_discount(amount):
    if amount > 1000 :
      return amount * 0.95
    else:
      return amount

p1 = Product(101, "Leptop", 50000)
p2 = Product(102, "Charger", 1000)

c1 = Cart("Hariom")
c1.add_product(p1)
c1.add_product(p2)

print(f"Total bill is : {c1.calculate_totla_amount()}")
c1.remove_product(p2)

print(f"Total number of cart : {Cart.cart_count()}")

