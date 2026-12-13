'''
28. Authentication System

Abstract:

Authentication

Derived:

OTPAuth
GoogleAuth
FacebookAuth
'''
from abc import ABC, abstractmethod

class Authentication(ABC):
  def __init__(self, user_id, email, is_authenticated=False):
    self.user_id = user_id
    self.email = email
    self.is_authenticated = is_authenticated

  @abstractmethod
  def authenticate(self):
    pass

  @abstractmethod
  def logout(self):
    pass

class OTPAuth(Authentication):
  def authenticate(self):
    otp = 1234
    try:
      user_otp = int(input("Enter otp : "))
      if otp == user_otp:
        self.is_authenticated = True
        return True
      return False

    except ValueError as e:
      print("Only integers excepted...")

  def logout(self):
    self.is_authenticated = False
    return True

class GoogleAuth(Authentication):
  def authenticate(self):
    google_id = "google123"
    u_google_id = input("Enter google id : ")

    if google_id == u_google_id:
      self.is_authenticated = True
      return True
    return False

  def logout(self):
    self.is_authenticated = False
    return True

class FaceBookAuth(Authentication):
  def authenticate(self):
    facebook_id = "facebook123"
    u_facebook_id = input("Enter facebook id : ")

    if facebook_id == u_facebook_id:
      self.is_authenticated = True
      return True
    return False

  def logout(self):
    self.is_authenticated = False
    return True

print("Authenticate")
print("1. by otp")
print("2. by google")
print("3. by facebook")

while True:
  try:
    choice = int(input("Enter choice :"))
    break
  except ValueError as e:
    print(e)

def user_input():
  user_id = input("Enter User id :")
  email = input("Enter email :")
  return user_id, email

match choice:
  case 1:
    id, email = user_input()
    otp = OTPAuth(id, email)
    print(f"Authentication...{otp.authenticate()}")
    print(f"Logout...{otp.logout()}")

  case 2:
    id, email = user_input()
    google = GoogleAuth(id, email)
    print(f"Authentication...{google.authenticate()}")
    print(f"Logout...{google.logout()}")

  case 3:
    id, email = user_input()
    facebook = FaceBookAuth(id, email)
    print(f"Authentication...{facebook.authenticate()}")
    print(f"Logout...{facebook.logout()}")

  case _:
    print("Invalid input...")
