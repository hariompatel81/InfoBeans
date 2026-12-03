try:
  with open('py.txt','r') as f:
    data = f.read()
    print(data)
    print("Operation success...")
except OSError as e:
  print(e)

print(f.close)