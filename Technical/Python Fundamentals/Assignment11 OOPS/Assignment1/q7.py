'''
Student Result Checker
Create a class Student with fields: name, mathMarks, scienceMarks.
Use setters to assign values. Add a method getAverage().
'''

class Student:
  def __init__(self):
    self.__name = None
    self.__math_marks = 0
    self.__science_marks = 0

  def set_name(self, name):
    self.__name = name

  def set_math_marks(self, math_marks):
    self.__math_marks = math_marks

  def set_science_marks(self, science_marks):
    self.__science_marks = science_marks

  def get_average(self):
    return ((self.__math_marks + self.__science_marks)/2)

s1 = Student()
s1.set_name("Hariom Patel")
s1.set_math_marks(85)
s1.set_science_marks(75)
print(f"Student avrage marks is : {s1.get_average()}")