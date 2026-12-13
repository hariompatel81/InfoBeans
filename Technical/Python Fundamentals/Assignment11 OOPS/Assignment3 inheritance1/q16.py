'''
16. E-commerce User Roles
User
Seller(User)
PremiumSeller(Seller)

Add premium benefits.
'''
class User:
  def __init__(self, id, name, email):
    self._id = id
    self._name = name
    self._email = email

  def display(self):
    print(f"ID : {self._id}\nName : {self._name}\nEmail : {self._email}")

class Seller(User):
  def __init__(self, id, name, email, store_name, product):
    super().__init__(id, name, email)
    self._store_name = store_name
    self._product = product

  def display(self):
    super().display()
    print(f"Store Name : {self._store_name}\nTotal Product : {self._product}")

  def add_product(self, product):
    self._product.append(product)

class PremiumSeller(Seller):
  def __init__(self,id, name, email, store_name, total_product, subscription_plan, discount_percentage):
    super().__init__(id, name, email, store_name, total_product)
    self._subscription_plan = subscription_plan
    self._discount_percentage = discount_percentage

  def access_premium_support(self):
    print("Premium support is now available to you.")

  def display(self):
    super().display()
    print(f"Suscription Plan : {self._subscription_plan}, Discount Percentage : {self._discount_percentage}")

p1 = PremiumSeller(101, "Hariom", "hp@gmail.com", "abc", ["p1", "p2", "p3", "p4"], "monthly", 5)
p1.display() 
s1 = Seller(101, "Hariom", "hp@gmail.com", "abc", ["p1", "p2", "p3", "p4"])
s1.add_product('p5')
s1.display()
