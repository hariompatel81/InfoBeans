try:
  age = 15

  assert age >= 18, "Age must be 18 or above"

except AssertionError as e:
  print(e)

