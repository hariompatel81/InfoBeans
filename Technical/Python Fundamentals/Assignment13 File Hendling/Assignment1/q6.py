'''
6. Replace Specific Word

Using r+ mode:
Replace every occurrence of:
Python
with:
Java
'''
with open('q6.txt','w') as file:
  file.write("Python is very essy. Python is very simple.")

with open('q6.txt','r+') as file:
  data = file.read()
  updated_data = data.replace('Python',"Java")
  file.seek(0)
  file.truncate()
  file.write(updated_data)
  file.seek(0)
  print('Data : ',file.read())