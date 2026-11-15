'''
Movie Rating System
Create a class Movie with fields: name, genre, and rating.
Use setters and create a method isHit() that returns true if rating ≥ 8.0.
'''

class Movie:
  def __init__(self):
    self.__name = None
    self.__genre = None
    self.__rating = 0.0

  def set_name(self, name):
    self.__name = name

  def set_genre(self, genre):
    self.__genre = genre

  def set_rating(self, rating):
    self.__rating = rating

  def is_hit(self):
    if self.__rating >= 8.0:
      return True
    else :
      return False

m1 = Movie()
m1.set_name("Dhurander")
m1.set_genre("Action")
m1.set_rating(5.0)
print(f"Movie is Hit :{m1.is_hit()}")
m2 = Movie()
m2.set_name("Dhurander2")
m2.set_genre("Action")
m2.set_rating(9.0)
print(f"Movie is Hit :{m2.is_hit()}")


  