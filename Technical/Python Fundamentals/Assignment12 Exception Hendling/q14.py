try:
  import math

  print(math.exp(1000))

except OverflowError as e:
  print(e)

