'''
1. Animal Sound System

Create parent class Animal and child classes:

Dog
Cat
Cow

Override sound() method.
'''
class Animal:
  def sound(self):
    print("Animal sound")

class Dog(Animal):
  def sound(self):
    print("Dog : Bark")

class Cat(Animal):
  def sound(self):
    print("Cat : Meow")

class Cow(Animal):
  def sound(self):
    print("Cow : Moo")

a1 = Animal()
d1 = Dog()
c1 = Cat()
cow = Cow()

a1.sound()
d1.sound()
c1.sound()
cow.sound()