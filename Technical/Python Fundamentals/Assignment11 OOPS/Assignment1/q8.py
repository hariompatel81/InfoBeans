'''
Mobile Phone Store
Create a class Mobile with fields: brand, model, price.
Use setters to set values. Create a method to check if phone is affordable (price < 20000).
'''

class Mobail:
  def __init__(self):
    self.__brand = None
    self.__model = None
    self.__price = 0

  def set_brand(self, brand):
    self.__brand = brand

  def set_model(self, model):
    self.__model = model

  def set_price(self, price):
    self.__price = price

  def check_affordable(self):
    if self.__price < 20000:
      return True
    else :
      return False

m1 = Mobail()
m1.set_brand("Apple")
m1.set_model("17 pro max")
m1.set_price(155000)
print(f"Is mobail affordable {m1.check_affordable()}")