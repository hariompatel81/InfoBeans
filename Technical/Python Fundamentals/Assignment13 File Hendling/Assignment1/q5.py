'''
5. Cursor Position Practice

Using tell() and seek():

Write data to a file
Print cursor position after each operation
Move cursor to different locations
Intermediate Level
'''
with open('q5.txt','w+') as file:
  file.write("Print cursor position after each operation")
  print(f"After writting curser position : {file.tell()}")
  file.seek(0)
  print(f"curser position : {file.tell()}")
  print(f"data : {file.read()}")
  print(f"curser position : {file.tell()}")
