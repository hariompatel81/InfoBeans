'''
8. Online Food Delivery

Parent:

FoodItem

Derived:

Pizza
Burger
Sandwich

Calculate total bill.

'''

class FoodItem:
  def __init__(self, id, name, price, quantity):
    self._id = id
    self._name = name
    self._price = price
    self._quantity = quantity

  def calculate_price(self):
    return self._price * self._quantity

  def display_details(self):
    print(f"Id : {self._id} Name : {self._name} Price : {self._price} Quantity : {self._quantity}")

class Pizza(FoodItem):
  def calculate_price(self):
    return (self._price + 30) * self._quantity

class Burger(FoodItem):
  def calculate_price(self):
    return (self._price + 20) * self._quantity
  
class Sandwich(FoodItem):
  def calculate_price(self):
    return (self._price + 15) * self._quantity

p1 = Pizza(101, "pizza", 100, 3)
b1 = Burger(102, "burger", 50, 2)
s1 = Sandwich(103, "sandwich", 80, 1)

food_items = [p1, b1, s1]
total = 0
for item in food_items:
  item.display_details()
  total += item.calculate_price()

print(f"Total revenue : {total}")
