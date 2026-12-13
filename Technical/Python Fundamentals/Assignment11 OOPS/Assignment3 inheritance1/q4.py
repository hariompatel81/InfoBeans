'''
4. Student Management

Base class Person.

Derived:

Student
Teacher

Add role-specific methods.
'''
class Person:
  def __init__(self, person_id, name, age):
    self._person_id = person_id
    self._name = name
    self._age = age

  def display_details(self):
    print(f"Id : {self._person_id}")
    print(f"Name : {self._name}")
    print(f"Age : {self._age}")

class Student(Person):
  def __init__(self, id, name, age):
    super().__init__(id, name, age)
    self.__marks = {}

  def submit_assignment(self, subject, assignment):
    print(f"{self._name} submitted {assignment} for {subject}")

  def view_marks(self):
    print(f"Student marks : {self.__marks}")

  def _update_marks(self, subject, marks):
    self.__marks[subject] = marks

class Teacher(Person):
  def __init__(self, id, name, age, subject):
    super().__init__(id, name, age)
    self._subject = subject

  def evaluate_assignment(self, student, marks):
    student._update_marks(self._subject, marks)
    print(f"{self._name} evaluated {student._name}'s assignment")

  def conduct_class(self):
    print(f"{self._name} is teaching {self._subject}")

s1 = Student(1001, "Hariom Patel", 22)
s1.display_details()
print()
t1 = Teacher(101, "Mr. pawan", 30, "python")
t1.display_details()
print()

t1.conduct_class()
s1.submit_assignment("python", "OOPS")
t1.evaluate_assignment(s1, 10)
s1.view_marks()
