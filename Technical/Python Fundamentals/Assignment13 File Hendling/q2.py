f = open("abc.txt", "r")
f.seek(8) # set curser to position 8
data = f.read() # read all data
print(data)

f.seek(0)
data = f.read(10) # read 10 charecter
print(data)

f.seek(0)
data = f.readline() # read the single line
print(data)

f.seek(0)
data = f.readlines() # read lines and return a list
print(data)

f.seek(0)
for line in f:
  print(line, end="")