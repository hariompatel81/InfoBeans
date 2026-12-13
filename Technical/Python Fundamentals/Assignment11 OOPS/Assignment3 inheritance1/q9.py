'''
9. Library Management

Parent:

LibraryItem

Derived:

Book
Magazine
Newspaper

Implement borrowing system.
'''
from datetime import date
class LibraryItem:
  def __init__(self, id, name):
    self._id = id
    self._name = name
    self._issue_date = None
    self._is_borrowed = False 

  def display(self):
    print(f"Id : {self._id} Name : {self._name} Issue Date :{self._issue_date}, Is Borrowed : {self._is_borrowed}")

  def borrow(self, issue_date):
    if self._is_borrowed:
      print(f"Item is alsready borrowed...")
    else :
      self._issue_date = issue_date
      self._is_borrowed = True
      print(f"{self._name} borrowed successfully...")

class Book(LibraryItem):
  pass

class Magazine(LibraryItem):
  pass

class NewsPaper(LibraryItem):
  pass

# object
b1 = Book(101, "Python Programming")
m1 = Magazine(102, "Science Monthly")
n1 = NewsPaper(103, "Daily News")

# borrowing
b1.borrow(date.today())
m1.borrow(date.today())
n1.borrow(date.today())

# details
print("\n---- Book Details ----")
b1.display()
print("\n---- Book Details ----")
m1.display()
print("\n---- Book Details ----")
n1.display()