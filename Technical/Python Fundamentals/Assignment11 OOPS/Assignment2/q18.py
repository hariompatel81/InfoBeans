'''
18. School Classroom System
Problem

Create classroom system.

Requirements

Classroom should:

maintain student objects
maintain class teacher
Functionalities
Add student
Remove student
Display class strength
Concepts Practiced
object aggregation
collections of objects
'''
class ClassRoom:
  def __init__(self, teacher):
    self.__students = []
    self.__teachers = teacher

  def add_student(self, s1):
    if s1 in self.__students:
      print("Student already exist...")
    else:
      self.__students.append(s1)
      print("Student added successfully...")

  def remove_student(self, s1):
    if s1 in self.__students:
      self.__students.remove(s1)
      print("Student removed successfully...")
    else:
      print("Student not exist...")

  def display_class_strength(self):
    print(f"Class Strength : {len(self.__students)}")

class Student:
  def __init__(self, id, name):
    self.__id = id
    self.__name = name

s1 = Student(101, "Hariom")
s2 = Student(102, "Shyam")

cr = ClassRoom("Mr. Pawan")
cr.add_student(s1)
cr.add_student(s2)
cr.display_class_strength()
cr.remove_student(s2)
cr.display_class_strength()