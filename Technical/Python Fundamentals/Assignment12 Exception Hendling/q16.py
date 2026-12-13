try:
  with open('q15.py','x') as f:
    pass

except FileExistsError as e :
  print(e)