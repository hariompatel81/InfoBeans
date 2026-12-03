print("Start")
try:
  f = None
  f = open("py.txt","w")
  data = input("Enter text : ")
  f.writelines(data)
except OSError as e:
  print(e)
finally:
  if f is not None:
    f.close()
print("End")
