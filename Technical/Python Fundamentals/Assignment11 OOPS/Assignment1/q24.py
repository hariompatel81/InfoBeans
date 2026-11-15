'''
14. Write a Java program to create a class called "School" with attributes for students, teachers, and classes, and methods to add and remove students and teachers, and to create classes.
'''

class School:
  def __init__(self, students, teachers, classes):
    self.__students = students #dictionary
    self.__teachers = teachers #list
    self.__classes = classes  #list

  def create_class(self,class_name):
    if class_name in self.__students:
      print(f"Class already exist...")
    else :
      self.__students[class_name] = []
      class_obj = Classes(class_name,None,[])
      self.__classes.append(class_obj)
      print("Class created successfully...")

  def add_students(self,class_obj, student):
    if  class_obj.get_class_name() in self.__students:
      if student in self.__students[class_obj.get_class_name()]:
        print(f"Student already exist")
      else :
        self.__students[class_obj.get_class_name()].append(student)
        class_obj.add_student(student)
    else :
      print("Invalide class name")

  def add_teachers(self, teacher):
    self.__teachers.append(teacher)

  def remove_students(self, class_obj, student):
    if class_obj.get_class_name() in self.__students:
      if student in self.__students[class_obj.get_class_name()]:
        self.__students[class_obj.get_class_name()].remove(student)
      else :
        print(f"Student not exist...")
    else :
      print("Invalide class name")

  def remove_teachers(self, teacher):
    if teacher in self.__teachers:
      self.__teachers.remove(teacher)
    else :
      print("Teacher not exist...")

  def display(self):
    print(f"Students: {self.__students}\nTeachers: {self.__teachers}\nClasses: {self.__classes}")

class Students:
  def __init__(self, roll_no, name, age):
    self.__roll_no = roll_no
    self.__name = name
    self.__age = age

  def display(self):
    print(f"{self.__roll_no}\t{self.__name}\t{self.__age}")

class Teachers:
  def __init__(self, id, name, age):
    self.__id = id
    self.__name = name
    self.__age = age

  def display(self):
    print(f"{self.__id}\t{self.__name}\t{self.__age}")

class Classes:
  def __init__(self, name, teacher, students):
    self.__name = name
    self.__teacher = teacher
    self.__students = students

  def add_student(self, student):
    if student in self.__students:
      print(f"Student already exist...")
    else :
      self.__students.append(student)
      print(f"student added successfully...")

  def remove_student(self,student):
    if student in self.__students:
      self.__students.remove(student)
      print("Student removed successfully...")
    else :
      print("Student not exist...")

  def get_class_name(self):
    return self.__name

  def display(self):
    print(f"{self.__name}\t{self.__teacher}\t{self.__students}")

s1 = Students(101,"Hariom",22)
s2 = Students(102,"Shyam",23)
s3 = Students(103,"Ram",20)
t1 = Teachers(101,"Pawan sir",40)
c1 = Classes("ITEP-20", t1, [s1,s2,s3])

s4 = Students(104,"Hariom",22)
s5 = Students(105,"Shyam",23)
s6 = Students(106,"Ram",20)
t2 = Teachers(101,"Soniya ma`am",35)
c2 = Classes("ITEP-19", t2, [s4,s5,s6])

sh1 = School({"c1":[s1,s2,s3],"c2":[s4,s5,s6]},[t1,t2],[c1,c2])

sh1.display()
sh1.create_class('c3')
sh1.display()
sh1.add_students(c2,s3)
sh1.add_teachers(t2)
sh1.remove_students(c1,s1)
sh1.remove_teachers(t1)