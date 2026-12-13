from abc import ABC,abstractmethod

class Person(ABC):
  def __init__(self, name, age, gender):
    self.__name = name
    self.__age = age
    self.__gender = gender

  @property
  def name(self):
    return self.__name

  @property
  def age(self):
    return self.__age

  @property
  def gender(self):
    return self.__gender
  
  @abstractmethod
  def get_details(self):
    pass
