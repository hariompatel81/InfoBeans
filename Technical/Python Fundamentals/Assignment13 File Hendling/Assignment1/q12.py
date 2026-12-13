'''
12. File Merge Program

Merge contents of 3 files into one file.
'''
files = ['first.txt', 'second.txt','third.txt']
with open('merge.txt','w') as output:

  for file in files:

    with open(file,'r') as f:
      
      data = f.read()

      output.write(data)
      output.write('\n')

  print("Data merged successfully...")
