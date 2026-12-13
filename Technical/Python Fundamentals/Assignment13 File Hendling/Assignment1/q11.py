'''
11. In-place Text Editor

Using r+:

Modify only specific positions in file
Example:
Replace character at position 10
'''
with open('q11.txt','r+') as file:
  data = input("Enter data : ")
  file.write(data)
  file.seek(0)
  content = file.read()

  position = 10
  new_char = 'z'

  if position < len(content):
    file.seek(position)
    file.write(new_char)

  else:
    print("Position not exist") 

print("File updated successfully...")
