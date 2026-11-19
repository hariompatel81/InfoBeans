'''
5. Write a Java program to create a class called "Book" with attributes for title, author, and ISBN, and methods to add and remove books from a collection.
'''

class Book:

  collection = []

  def __init__(self, title, auther, ISBN):
    self.title = title
    self.auther = auther
    self.ISBN = ISBN

  def add(self):
    Book.collection.append(self)

  def remove(self):
    if self in Book.collection:
        Book.collection.remove(self)
        print("Book deleted")

  def display(self):
    print(f"{self.title}\t{self.auther}\t{self.ISBN}")

# create book refrences and add to collection
b1 = Book("t1","a1","1234567890000")
b1.add()
b2 = Book("t2","a2","1234567890000")
b2.add()
b3 = Book("t3","a3","1234567890000")
b3.add()
b4 = Book("t4","a4","1234567890000")
b4.add()

print(f"Collection lenght : {len(Book.collection)}")
book2 = Book.collection[1]
book2.display()

# removing book from collection
b2.remove()

print(f"Now collection lenght : {len(Book.collection)}")
book2 = Book.collection[1]
book2.display()
