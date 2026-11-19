'''
6. Shopping Cart and Checkout 
Intermediate 
Concepts: Loops, conditions, functions, lists, dictionaries 
Requirements 
Store products and prices. 
Allow customers to add items and quantities. 
Calculate item-wise and total costs. 
Apply discounts based on purchase value. 
Generate a final bill. 
Bonus: Implement removing an item and checking product availability. 
'''

product = {
  "water bottal" : 100,
  "bag" : 200,
  "chair" : 300,
  "ac" : 50000,
  "fan" : 20000,
  "light" : 200,
  "camra" : 10000,
  "book" : 120,
  "charger" : 500
}

price_item_wise = {}
item_wise_total_cost = {}

def display_product(product):
  for key, value in product.items():
    print(f"{key} : {value}")

def calc_item_wise_total_cost(product, price_item_wise):
  total = 0
  for key in price_item_wise:
    total += int(product[key]) * int(price_item_wise[key])
  return total

def apply_discount(amount):
  if amount > 1000:
    return amount * 0.95
  else:
    print(f"you need to percesh {1000-amount} rupees product more to get 10% discount...")

while True:
  ans = input("Do you want to perches more items (y/n):")
  if ans == "y":
    name = input("Enter item name : ")
    quantity = input("Enter item quantity :")
    price_item_wise[name] = quantity
  else:
    break

total = calc_item_wise_total_cost(product, price_item_wise)
print(f"Final bill : {apply_discount(total)}")