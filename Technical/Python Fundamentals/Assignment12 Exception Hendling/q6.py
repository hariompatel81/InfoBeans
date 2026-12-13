try:
  student = {
    'name' : 'Hariom patel',
    'age' : 22
  }

  print(student['marks'])
except KeyError as e:
  print(e)