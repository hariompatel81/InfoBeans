'''
2. Write a Java program to create a class called "Dog" with a name and breed attribute. Create two instances of the "Dog" class, set their attributes using the constructor and modify the attributes using the setter methods and print the updated values.
'''
class Dog:
  def __init__(self, name, breed):
    self.__name = name
    self.__breed = breed

  def set_name(self, name):
    self.__name = name

  def set_breed(self, breed):
    self.__breed = breed

  def dispaly(self):
    print(f"{self.__name}\t{self.__breed}")

d1 = Dog("Go Go", "Labrador Retriever")
d1.dispaly()
d2 = Dog("seru", "Indian Spitz")
d2.dispaly()

d1.set_name("seru")
d1.set_breed("Indian Spitz")

d2.set_name("Go Go")
d2.set_breed("Labrador Retriever")

d1.dispaly()
d2.dispaly()


  