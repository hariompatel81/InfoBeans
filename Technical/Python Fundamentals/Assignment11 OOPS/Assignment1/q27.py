'''
17. Write a Java program to create a class called "Movie" with attributes for title, director, actors, and reviews, and methods for adding and retrieving reviews.
'''

class Movie:
  def __init__(self, title, director, actors):
    self.title = title
    self.director = director
    self.actore = actors
    self.reviews = []

  def add_review(self, review):
    self.reviews.append(review)

  def retrieving_reviews(self):
    return self.reviews

m1 = Movie("Dhurandhar", "Hariom", "Hariom")
m1.add_review("Good")
m1.add_review("very good")
print(m1.retrieving_reviews())

