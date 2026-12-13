try:
  def function():
    raise RuntimeError('Something went wrong...')

  function()

except RuntimeError as e:
  print(e)

