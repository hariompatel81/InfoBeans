'''
14. Reverse File Content

Read file and write reversed content into another file.
'''

with open('q14.txt','w') as file:
  with open('notes.txt','r') as f:

    data = f.read()

    revers = data[::-1]

    file.write(revers)      

print("Content reversed successfully...")
