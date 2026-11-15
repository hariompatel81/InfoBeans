'''
10. Write a Java program to create a class called "Student" with a name, grade, and courses attributes, and methods to add and remove courses.
'''

class Student:
  def __init__(self, name, grade, courses):
    self.name = name
    self.grade = grade
    self.courses = courses

  def add_course(self, course):
    self.courses.append(course)

  def remove_course(self, course):
    if course in self.courses:
      self.courses.remove(course)

  def get_courses(self):
    return self.courses

s1 = Student("Hariom", "A", ['c1',"c2",'c3','c4'])
print(s1.get_courses())
s1.add_course('c5')
print(s1.get_courses())
s1.remove_course('c3')
print(s1.get_courses())

