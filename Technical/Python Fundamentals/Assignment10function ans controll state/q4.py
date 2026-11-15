'''
4. Restaurant Billing System 
Beginner–Intermediate 
Concepts: Loops, conditions, functions 
Requirements 
Display a menu with item prices. 
Let customers select items and quantities. 
Calculate the running bill. 
Apply discounts based on the bill amount. 
Calculate the final bill, including tax. 
Bonus: Add coupon codes and repeat-order functionality.
'''

def display_manu():
  print()
  print("----------Manu----------")
  print("Item 1 Tomato Soup : 100")
  print("Item 2 Sweet Corn Soup : 120")
  print("Item 3 Paneer Tikka : 250")
  print("Item 4 Jeera Rice : 100")
  print("Item 5 Chilli Paneer : 230")
  print()

def calculate_bill(order):
  bill = 0
  d = {1 : 100, 2 : 120, 3: 250, 4:100, 5:230}
  for key,value in order.items():
    bill += d[key]*value

  print()
  print(f"Your bill is {bill}")
  print()

  if bill > 1000:
    bill -= (bill*0.05)
    print(f"After giving '5%' discount : {bill}")
    print()
  else :
    print(f"To get '5%' discount you have to perches {1000-bill} rupees items...")
    print()

  bill += (bill*0.18)
  print(f"After adding 18% Tax bill is : {bill}\n")
  return bill

def take_order():
  while True:
    order = int(input("Enter item number :"))
    if order < 1 or order > 5 or order == "":
      print("\nInvalid input...\n")
    else :
      break

  while True:
    quantity = int(input("Enter Quantity :"))
    if quantity < 1:
      print("\nInvalide input...\n")
    else :
      break

  return order, quantity


add_order = {}
bill = 0

print()
print("------ Welcome to our restourant ------")
display_manu()

print("What whoud you like to order :")
order, quantity = take_order()
add_order[order] = quantity

while True:
  print()
  display_manu()
  print()
  ans = input("Do you want to add more item (y/n):")
  if ans == "y":
    order, quantity = take_order()
    if order in add_order:
      add_order[order] += quantity
    else :
      add_order[order] = quantity
  elif ans != "n":
    print("\nInvalid input\n")
  else :
    if add_order:
      bill = calculate_bill(add_order)
      if bill > 800:
        x = input("Do you want to apply cuppan (y/n):")
        if x == "y":
          cupan = input("Enter cupan :")
          if cupan == "SAVE10":
            bill -= 10
          elif cupan == "SAVE100":
            bill -= 100
          else :
            print("\nInvalid cupan\n")
        elif x != "n":
          print("\nInvalid cupan\n")
      print(f"Your final bill is : {bill}")
      add_order = {}
    else :
      break

    

