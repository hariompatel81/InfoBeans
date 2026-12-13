try:
  with open('temp','r') as f:
    print(f.read())

except (IsADirectoryError, PermissionError) as e:
  print(e)


