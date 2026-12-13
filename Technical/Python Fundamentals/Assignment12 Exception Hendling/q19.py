try:
  import os

  os.listdir("q18.py")

except NotADirectoryError as e:
  print(e)