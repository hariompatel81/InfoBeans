'''
2. Count Characters

Using r+ mode:

Open a file
Read all contents
Print total number of characters
'''
with open('q2.txt','w') as file:
  file.write("Python is awesome")

with open('q2.txt','r+') as file:
  data = file.read()
  print(f'count : {len(data)}')
