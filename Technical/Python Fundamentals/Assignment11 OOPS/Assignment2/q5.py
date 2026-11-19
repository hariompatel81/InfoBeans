'''
5. Library Management System
Problem

Design a library system.

Requirements

Each book should contain:

book id
title
author
availability status
Functionalities
Issue book
Return book
Display availability
Count total books using class variable
Additional Challenge

Prevent issuing already issued books.

Concepts Practiced
object state changes
boolean flags
class variables
'''

class Book:
  def __init__(self, book_id, title, auther, status):
    self.__book_id = book_id
    self.__titel = title
    self.__auther = auther
    self.status = status

class Library:

  all_books = []
  issued_book = []

  def add_book(self, book):
    Library.all_books.append(book)
    print("Book added successfully")

  def remove_book(self, book):
    if book in Library.all_books:
      Library.all_books.remove(book)
      print("Book removed successfully")
    else:
      print("Book not found")

  def issue_book(self, book):
    if book not in Library.issued_book:
      self.remove_book(book)
      Library.issued_book.append(book)
    else :
      print("Book already issued")

  def return_book(self, book):
    if book in Library.issued_book:
      Library.issued_book.remove(book)
      Library.all_books.append(book)
    else: 
      print("Book not exist")

  def is_available(self, book):
    if book in Library.all_books:
      return True
    else:
      return False
  

b1 = Book(101, "book1", "Hariom", True)
b2 = Book(102, "book2", "om", False)

l1 = Library()
l1.add_book(b1)
l1.issue_book(b1)
l1.return_book(b1)
print(f"Book available : {l1.is_available(b1)}")
l1.remove_book(b1)
print(f"Book available : {l1.is_available(b1)}")