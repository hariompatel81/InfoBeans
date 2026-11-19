'''
11. E-Commerce Product System
Problem

Create product system for online store.

Requirements

Each product should have:

product name
price
category
Functionalities
Apply GST using static method
Apply category discount
Display final price
Concepts Practiced
static methods
calculations
reusable logic
'''

class Product:
  def __init__(self, name, price, catagory):
    self.__name = name
    self.__price = price
    self.__catagory = catagory

  @staticmethod
  def apply_gst(amount):
    return amount + amount*0.18

  def apply_category_discount(self):
    if self.__catagory == "Electronics":
      return self.__price * 0.95
    elif self.__catagory == "Toys":
      return self.__price * 0.90
    else:
      return self.__price

  def display_final_price(self):
    amount = self.apply_category_discount()
    print(f"Final price : {self.apply_gst(amount)}")

p1 = Product("Leptop", 50000, "Electronics")
p2 = Product("Babby`s toy", 1000, "Toy")
p1.display_final_price()


# class Product:
#   def __init__(self,name, price, category):
#     self.__name = name
#     self.__price = price
#     self.__category = category

#   def get_price(self):
#     return self.__price

#   def get_category(self):
#     return self.__category

# class Amazon:
#   def __init__(self):
#     self.add_to_cart = []

#   @staticmethod
#   def apply_gst(amount):
#     return amount + amount*0.18

#   def calculate_total(self):
#     total = 0
#     for i in self.add_to_cart:
#       if i.get_category() == "Electronics":
#         total += i.get_price()*0.95
#       elif i.get_category() == "Toys":
#         total += i.get_price()*0.90
#       else:
#         total += i.get_price()
#     return total
  
#   def add_product(self, product):
#     self.add_to_cart.append(product)

#   def display_final_price(self):
#     total = self.calculate_total()
#     print(f"Final price : {Amazon.apply_gst(total)}")

# p1 = Product("Leptop", 50000, "Electronics")
# p2 = Product("babby`s toy", 1000, "Toys")