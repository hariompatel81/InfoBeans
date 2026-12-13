try:
  x = 100

  def display():
    print(x)
    x = 200

  display()

except UnboundLocalError as e:
  print(e)

