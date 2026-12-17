'''
12. Authentication System
Problem Statement

Users can login using multiple methods.

Create:

abstract class Authentication

Child:

OTPAuth
GoogleAuth
FingerprintAuth
'''
from abc import ABC, abstractmethod

class Authentication(ABC):
  # def __init__(self, user_name, password):
  #   self.__name = user_name
  #   self.__password = password

  # @property
  # def name(self):
  #   return self.__name

  # @property
  # def password(self):
  #   return self.__password
  
  @abstractmethod
  def login(self):
    pass

class OTPAuth(Authentication):
  def __init__(self, name, password, otp=None):
    self.__name = name
    self.__password = password
    self.__otp = otp

  @property
  def otp(self):
    return self.__otp
  
  @otp.setter
  def otp(self, otp):
    self.__otp = otp
  
  def login(self):
    otp = "1234"
    if self.otp == otp:
      print("Login successfull...")
    else:
      print("Invalid otp...")

class GoogleAuth(Authentication):
  def __init__(self, google_id):
    self.__google_id = google_id

  def login(self):
    google_id = "hp123"

    if self.__google_id == google_id:
      print("Login Successfull...")
    else:
      print("Invalid google id...")

class FingerPrintAuth(Authentication):
  def login(self):
    print(f"Login successfull...")

# login by otp
user_name = input("Enter user name : ")
password = input("Enter password : ")
otp_auth = OTPAuth(user_name, password)
print("Check otp to your register email...")
otp_auth.otp = input("Enter otp : ")
otp_auth.login()

# login by google
google_id = input("Enter google id : ")
google_auth = GoogleAuth(google_id)
google_auth.login()

# login by finger print
print("Tuch your fingur print...")
finger = FingerPrintAuth()
finger.login()

