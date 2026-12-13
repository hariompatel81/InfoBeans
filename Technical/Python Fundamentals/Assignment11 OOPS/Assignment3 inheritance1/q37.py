'''
37. Social Login System

Methods:

login()

Implement:

GoogleLogin
GitHubLogin
LinkedInLogin
'''
from abc import ABC, abstractmethod
class Social(ABC):
  @abstractmethod
  def login(self):
    pass

class GoogleLogin(Social):
  def login(self):
    print("Google Login...")

class GitHubLogin(Social):
  def login(self):
    print("Github Login...")

class LinkdinLogin(Social):
  def login(self):
    print("Linkdin Login...")

gl = GoogleLogin()
gl.login()

gh = GitHubLogin()
gh.login()

ld = LinkdinLogin()
ld.login()
