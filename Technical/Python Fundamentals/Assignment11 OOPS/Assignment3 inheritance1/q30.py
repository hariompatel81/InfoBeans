'''
30. Restaurant Management

Abstract:

Restaurant

Derived:

PizzaRestaurant
BurgerRestaurant

Prepare food differently.
'''
from abc import ABC, abstractmethod

class Restaurant(ABC):
  @abstractmethod
  def prepare_food(self):
    pass

class PizzaRestaurant(Restaurant):
  def prepare_food(self):
    print(f"Pizza prepared...")

class BurgerRestaurant(Restaurant):
  def prepare_food(self):
    print(f"Burger prepared...")

p1 = PizzaRestaurant()
p1.prepare_food()
b1 = BurgerRestaurant()
b1.prepare_food()
