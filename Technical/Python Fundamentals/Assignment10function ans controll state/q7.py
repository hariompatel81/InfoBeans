'''
7. Password Strength Checker 
Intermediate 
Concepts: Conditions, loops, functions, strings 
Requirements 
Accept a password from the user. 
Check its length. 
Check for uppercase and lowercase letters. 
Check for digits and special characters. 
Classify it as weak, medium, or strong according to your defined rules. 
Bonus: Display suggestions to improve a weak password. 
'''
def check_len(str):
  return len(str)

def check_upper(str):
  for i in str:
    if ord(i) >= 65 and ord(i) <= 90:
      return True
  return False 

def check_lower(str):
  for i in str:
    if ord(i) >= 97 and ord(i) <= 122:
      return True
  return False
 
def check_digit(str):
  for i in str:
    if ord(i) >= 48 and ord(i) <= 57:
      return True
  return False
 
def check_special(str):
  for i in str:
    if not ((ord(i) >= 65 and ord(i) <= 90) or (ord(i) >= 97 and ord(i) <= 122) or (ord(i) >= 48 and ord(i) <= 57)):
      return True
  return False 

def check_password_level(password):
  score = 0
  if check_upper(password):
    score += 1
  if check_lower(password):
    score += 1
  if check_digit(password):
    score += 1
  if check_special(password):
    score += 1

  if score == 4:
    return "Strong"
  elif score == 3:
    return "Medium"
  else:
    return "Weak"

def main():
  password = input("Enter Password : ")
  print(f"Password length : {check_len(password)}")
  print(f"Password cuntain uppercase :{check_upper(password)}")
  print(f"Password cuntain lowercase :{check_lower(password)}")
  print(f"Password cuntain digit :{check_digit(password)}")
  print(f"Password cuntain special charecter :{check_special(password)}")
  print(f"Password level : {check_password_level(password)}")

main()