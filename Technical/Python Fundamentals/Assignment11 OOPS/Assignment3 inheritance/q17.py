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

class ProgrammingCourse(Course):
  def __init__(self):
    pass

class PythonCourse(ProgrammingCourse):
  def __init__(self):
    pass

