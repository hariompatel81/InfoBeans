'''
1. Read and Modify First Word

Using r+ mode:

Create a file containing:

Hello World
Replace Hello with Hi
'''
with open('q1.txt','w') as file:
  file.write("Hello World")

with open('q1.txt','r+') as file:
  data = file.read()

  updated_data = data.replace("Hello","Hi",1)

  file.seek(0)
  file.write(updated_data)
  file.truncate()
  file.seek(0)
  
  print(file.read())
