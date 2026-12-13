'''
12. University System
Person
Student(Person)
GraduateStudent(Student)

Add thesis information.
'''
class Person:
  def __init__(self, person_id, name, age):
    self._person_id = person_id
    self._name = name
    self._age = age

  def display_person_details(self):
    print(f"Person Id : {self._person_id}\nName : {self._name}\nAge : {self._age}")

class Student(Person):
  def __init__(self, person_id, name, age, student_id, course, year):
    super().__init__(person_id, name, age)
    self._student_id = student_id
    self._course = course
    self._year = year

  def display_student_details(self):
    super().display_person_details()
    print(f"Student Id : {self._student_id}\nCourse : {self._course}\nYear : {self._year}")

class GraduateStudent(Student):
  def __init__(self, p_id, name, age, s_id, course, year, thesis_title, thesis_guide, research_area):
    super().__init__(p_id, name, age, s_id, course, year)
    self._thesis_title = thesis_title
    self._thesis_guide = thesis_guide
    self._research_area = research_area

  def display_graduate_student_details(self):
    super().display_student_details()
    print(f"Thesis Title : {self._thesis_title}\nThesis Guide : {self._thesis_guide}\nResearch Area : {self._research_area}")

p1 = Person(101, "Hariom", 22)
p1.display_person_details()
s1 = Student(101, "Hariom", 22, 1001, "CSE", 2026)
s1.display_student_details()
g1 = GraduateStudent(101, "Hariom", 22, 1001, "CSE", 2026, "Machine Learning Application", "Dr. Sharma", "Artificial Intelligence")
g1.display_graduate_student_details()