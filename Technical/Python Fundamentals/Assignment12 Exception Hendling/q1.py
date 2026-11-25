try:
  a = int(input("Enter a number :"))
  b = int(input("Enter b number :"))
  c = a/b
except TypeError as e:
  print("Invalid Input...")
except ZeroDivisionError as e:
  print("Dinominatore should be greater than 0...",e)
except:
  print("Error")
finally:
  print("Finally Executed...")

