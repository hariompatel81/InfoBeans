'''
13. Write a Java program to create a class called "Inventory" with a collection of products and methods to add and remove products, and to check for low inventory.
'''

class Inventory:
  def __init__(self):
    self.product = {}

  def add_product(self, product, quantity):
    if product in self.product:
      self.product[product] += quantity 
    else :
      self.product[product] = quantity

  def remove_product(self, product):
    if product in self.product:
      del self.product[product]
      print(f"{product} deleted successfully....\n")
    else :
      print(f"Product not found...\n")

  def check_low_inventary(self,low_inventary = 5):
    print("Low inventary list")
    for prod,qua in self.product.items():
      if qua <= low_inventary:
        print(f"{prod} : {qua}")
    print()

  def display_product(self):
    if not self.product:
      print("There is no product...\n")
    else :
      print("Product list...")
      for product, quantity in self.product.items():
        print(f"{product} : {quantity}")
      print()

i1 = Inventory()
i1.display_product()
i1.add_product("Laptop",20)
i1.add_product("Mobail",10)
i1.add_product("pen",4)
i1.add_product("pencil",10)

i1.display_product()
print("check low inventry....")
i1.check_low_inventary()

i1.remove_product("pen")
i1.display_product()