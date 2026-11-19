'''
Q5. OOP Programming Question: Product Management System
Intermediate Level
 10 Marks


Problem Statement:

Develop a Product Management System using Python OOP concepts.

Create a class named Product with the following attributes:
- product_id
- product_name
- category
- price
Requirements
1. Create a Product class with an appropriate constructor.
2. Create at least 5 product objects with different prices.
3. Store all product objects inside a list.
4. Implement a method display_product() to display product details.
5. Find and display the product having the second-highest price.
6. Display all products whose price is greater than ₹10,000.
7. Calculate and display the average price of all products.
8. Product must be unique on the basis of id
'''

class Product:
  def __init__(self, product_id, product_name, category, price):
    self.__product_id = product_id
    self.__product_name = product_name
    self.__category = category
    self.__price = price

  def display_product(self):
    print(f"Id : {self.__product_id} : Name : {self.__product_name} : Category : {self.__category} : Price : {self.__price}")

  def get_price(self):
    return self.__price

class ProductManager:
  def __init__(self):
    self.__all_products = []

  def add_product(self, p):
    self.__all_products.append(p)

  def find_sec_hig_price(self):
    max = float('-inf')
    sec_max = float('-inf')
    for p in self.__all_products:
      if p.get_price() > max:
        sec_max = max
        max = p.get_price()
      elif p.get_price() > sec_max and p.get_price() < max:
        sec_max = p.get_price()
    print(f"Secound highest price : {sec_max}")

  def dispaly(self):
    for p in self.__all_products:
      if p.get_price() > 10000:
        p.display_product()

  def calc_avg_price(self):
    total = 0
    for p in self.__all_products:
      total += p.get_price()

    print(f"Average price of all products : {total/ len(self.__all_products)}")

p1 = Product(101, "Leptop", "Electronic", 50000)
p1.display_product()
p2 = Product(102, "Charger", "Electronic", 1000)
p2.display_product()
p3 = Product(103, "Mobail", "Electronic", 20000)
p3.display_product()
p4 = Product(104, "T-sirt", "Cloth", 500)
p4.display_product()
p5 = Product(105, "Jins", "Cloth", 900)
p5.display_product()

pm = ProductManager()
pm.add_product(p1)
pm.add_product(p2)
pm.add_product(p3)
pm.add_product(p4)
pm.add_product(p5)

pm.find_sec_hig_price()
pm.dispaly()
pm.calc_avg_price()

