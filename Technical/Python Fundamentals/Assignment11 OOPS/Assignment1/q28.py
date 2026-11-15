'''
18. Write a Java program to create a class called "Restaurant" with attributes for menu items, prices, and ratings, and methods to add and remove items, and to calculate average rating.
'''

class Restaurant:
  items = {}
  rating = 0.0
  def __init__(self):
    self.item_name = None
    self.price = None
    self.rating = None

  def display_menu(self):
    print(f"Items : {Restaurant.items}")

  def add_item(self, item_name, price, rating):
    Restaurant.items[item_name] = (item_name, price, rating)
    Restaurant.rating += rating

  def remove_item(self, item_name):
    Restaurant.items.pop(item_name)

  def calculate_average_rating(self):
    return Restaurant.rating / len(Restaurant.items)

r1 = Restaurant()
r1.display_menu()
r1.add_item("Roty", 8, 4)
r1.display_menu()
r1.add_item("sabji", 250, 3.4)
r1.display_menu()
print(f"Average Rating : {r1.calculate_average_rating()}")
r1.remove_item("sabji")
r1.display_menu()



