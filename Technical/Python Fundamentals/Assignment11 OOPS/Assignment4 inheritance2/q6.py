'''
6. Exam Evaluation System
Problem Statement

Marks are evaluated differently.

Create:

abstract class Exam

Child:

MCQExam
PracticalExam
VivaExam

Each calculates grades differently.
'''
from abc import ABC, abstractmethod

class Exam(ABC):
  def __init__(self, marks):
    self.__marks = marks

  @property
  def marks(self):
    return self.__marks

  @abstractmethod
  def calc_grade(self):
    pass

class MCQExam(Exam):
  def calc_grade(self):
    marks = self.marks
    if marks >= 8:
      return 'A'
    elif marks >= 6:
      return 'B'
    elif marks >= 4:
      return 'C'
    else:
      return 'D'

class PracticalExam(Exam):
  def calc_grade(self):
    marks = self.marks
    if marks >= 30:
      return 'A'
    elif marks >= 20:
      return 'B'
    elif marks >= 10:
      return 'C'
    else:
      return 'D'

class VivaExam(Exam):
  def calc_grade(self):
    marks = self.marks
    if marks >= 35:
      return 'A'
    elif marks >= 25:
      return 'B'
    elif marks >= 15:
      return 'C'
    else:
      return 'D'

# out of 10
mcq = MCQExam(10)
print(f"MCQ grade : {mcq.calc_grade()}")

# out of 40
practical = PracticalExam(40)
print(f"Practical grade : {practical.calc_grade()}")

# out of 50
viva = VivaExam(50)
print(f"Viva grade : {viva.calc_grade()}")
