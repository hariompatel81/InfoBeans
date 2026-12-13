'''
7. Copy File Content

Using file modes:

Read one file
Write contents into another file
'''
data = ''
with open('q7.txt','r') as file:
  data = file.read()

with open('q70.txt','w') as file:
  file.write(data)

