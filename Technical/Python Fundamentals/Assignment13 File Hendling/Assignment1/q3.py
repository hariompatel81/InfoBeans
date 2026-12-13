'''
3. Create and Write

Using w+ mode:

Create a file named notes.txt
Write 5 lines into it
Read and display all lines
'''
with open('notes.txt','w+') as file:
  file.writelines(['Python is high level\n','Platform independent\n','multiperadigm\n','Open source\n','interprited and compiled programming language.\n'])

  file.seek(0)
  data = file.readlines()
  print(data)
  for i in data:
    print(i,end="")