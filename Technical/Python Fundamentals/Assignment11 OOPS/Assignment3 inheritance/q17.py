'''
17. Online Course Platform
Course
ProgrammingCourse
PythonCourse

Add certification system.
'''
class Course:
  def __init__(self, course_id, course_name, duration):
    self._course_id = course_id
    self._course_name = course_name
    self._duration = duration
    self._is_completed = False

  def display_course_details(self):
    print(f"Course Id : {self._course_id} Course Name : {self._course_name} Duration : {self._duration}")

  def complete_course(self):
    self._is_completed = True
    print("Course completed successfully!")

class ProgrammingCourse(Course):
  def __init__(self,course_id, course_name, course_duration, programming_language, difficulty_level):
    super().__init__(course_id, course_name, course_duration)
    self._programming_language = programming_language
    self._difficulty_level = difficulty_level

  def display_programming_details(self):
    super().display_course_details()
    print(f"Programming Language : {self._programming_language} Difficulty Level : {self._difficulty_level}")

  def show_syllabus(self):
    print("Python Course Syllabus:")
    print("1. Variables and Data Types")
    print("2. Conditional Statements")
    print("3. Loops")
    print("4. Functions")
    print("5. OOP")
    print("6. Exception Handling")

class PythonCourse(ProgrammingCourse):
  def __init__(self, course_id, course_name, duration, programming_language, difficulty_level, instructor_name, final_score):

      super().__init__(course_id, course_name, duration, programming_language, difficulty_level)

      self._instructor_name = instructor_name
      self._final_score = final_score
      self._is_certified = False

  def check_eligibility(self):
    return self._is_completed and self._final_score >= 60

  def generate_certificate(self):
    if self.check_eligibility():
      self._is_certified = True
      print("Certificate generated successfully!")
    else:
      print("You are not eligible for certification.")

  def display_certificate(self):
    if self._is_certified:
      print("\n======= Certificate Details =======")
      print(f"Course : {self._course_name}")
      print(f"Instructor : {self._instructor_name}")
      print(f"Final Score : {self._final_score}")
      print("Status : Certified")
    else:
        print("No certificate has been generated.")

p1 = PythonCourse(101, "Python Programming", "3 Months", "Python", "Beginner", "ABC", 85)

p1.display_programming_details()
p1.show_syllabus()

p1.complete_course()
p1.generate_certificate()
p1.display_certificate()
