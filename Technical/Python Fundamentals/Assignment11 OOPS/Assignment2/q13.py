'''
13. Exam Portal
Problem

Create exam management system.

Requirements

Each exam object:

exam name
total marks
passing marks
Functionalities
Check pass/fail
Calculate grade
Maintain total exams conducted
'''

class Exam:
  __count = 0

  def __init__(self, exam_name, total_marks, passing_marks):
    self.__exam_name = exam_name
    self.__total_marks = total_marks
    self.__passing_marks = passing_marks
    Exam.__count += 1

  def check_result(self, marks):
    if marks < self.__passing_marks:
      return "Fail"
    else:
      return "Pass"

  def calc_grade(self, marks):
    if marks >= 75:
      return 'A'
    elif marks >= 60:
      return 'B'
    elif marks >= 45:
      return 'C'
    elif marks >= 33:
      return 'D'
    else:
      return 'E'
  @classmethod
  def total_exam(cls):
    return cls.__count

e1 = Exam('e1',100,33)
e2 = Exam('e2',100,33)

print(f"Total exam : {Exam.total_exam()}")
marks = int(input("Enter marks :"))
print(f"Result : {e1.check_result(marks)}")
print(f"Grade : {e1.calc_grade(marks)}")