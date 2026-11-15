'''
1. Write a Java program to create a class called "Person" with a name and age attribute. Create two instances of the "Person" class, set their attributes using the constructor, and print their name and age.
'''

class Person:
  def __init__(self, name, age):
    self.__name = name
    self.__age = age

  def get_name(self):
    return self.__name
  
  def dispaly(self):
    print(f"{self.__name}\t{self.__age}")

p1 = Person("Hariom Patel", 22)
p1.dispaly()
p2 = Person("Shyam Choudhary", 23)
p2.dispaly()
print(p2.get_name())

