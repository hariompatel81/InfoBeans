'''
11. Write a Java program to create a class called "Library" with a collection of books and methods to add and remove books.
'''

class Library:
  def __init__(self):
    self.books = []

  def add_books(self, book):
    self.books.append(book)

  def remove_books(self, book):
    if book in self.books:
      self.books.remove(book)

  def get_collection(self):
    return self.books

l1 = Library()
l1.add_books("gita")
print(l1.get_collection())
l1.add_books('ramayana')
print(l1.get_collection())
l1.add_books('rich dad poor dad')
print(l1.get_collection())
l1.remove_books('rich dad poor dad')
print(l1.get_collection())