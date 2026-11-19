'''
14. Restaurant Billing System
Problem

Create restaurant order system.

Requirements

Each order:

table number
ordered items
prices
Functionalities
Add items
Remove items
Calculate total bill
Add service tax using static method
'''
class Order:

  __items = {
    "item1":100,
    "item2":200,
    "item3":300
             }

  def __init__(self, table_no):
    self.__table_no = table_no
    self.__order_items = []

  def add_item(self, item):
    self.__order_items.append(item)
    print("Item added successfully...")

  def remove_item(self, item):
    self.__order_items.remove(item)
    print("Item removed successfully...")

  def calc_total_price(self):
    total = 0
    for i in self.__order_items:
      total += Order.__items[i]
    return total + Order.add_item(total)

  @staticmethod
  def add_tax(price):
    return price * 0.18

obj = Order(101)
obj.add_item("item1")
obj.add_item("item2")
obj.add_item("item3")
obj.remove_item('item3')
print(f"Total price : {obj.calc_total_price()}")
