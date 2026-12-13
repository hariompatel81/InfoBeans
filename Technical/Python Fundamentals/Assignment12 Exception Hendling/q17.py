try:
  with open('temp','w') as f:
    f.write("Hello")

except (PermissionError,FileNotFoundError) as e:
  print(e)

