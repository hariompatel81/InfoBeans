'''
4. Student Grade System
Problem
Create a student result management system.
Requirements
Each student should have:
roll number
name
marks in 3 subjects
Functionalities
Calculate total marks
Calculate percentage
Assign grade:
A → 90+
B → 75+
C → 50+
Fail otherwise
Track total students
Concepts Practiced
instance methods
conditional logic in classes
object-based calculations
'''

class Student:

  __count = 0

  def __init__(self, roll_no, name, marks):
    self.__roll_no = roll_no
    self.__name = name
    self.__marks = marks
    Student.__count += 1

  @classmethod
  def get_count(cls):
    return cls.__count

  def total_marks(self):
    total = 0
    for i in self.__marks:
      total += i
    return total

  def calculate_percentage(self):
    return self.total_marks() / 100

  def assign_grade(self):
    if self.calculate_percentage() > 90:
      return 'A'
    elif self.calculate_percentage() > 75:
      return 'B'
    elif self.calculate_percentage() > 50:
      return 'C'
    else :
      return 'Fail'

s1 = Student(101, "Hariom", [75,78,70])
s2 = Student(102, "Kapil", [54,65,89])
s3 = Student(103, "Harshit", [54,68,90])

print(f"Total number of students : {Student.get_count()}")
print(f"Student1 total marks : {s1.total_marks()}")
print(f"Student1 percentage : {s1.calculate_percentage()}")
print(f"Student1 grade : {s1.assign_grade()}")
