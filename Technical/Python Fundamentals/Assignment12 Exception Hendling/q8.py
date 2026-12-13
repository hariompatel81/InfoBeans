try:
  with open('student.txt','r') as file:
    data = file.read()
    print(data)

except FileNotFoundError as e:
  print(e)

  