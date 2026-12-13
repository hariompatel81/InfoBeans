'''
34. Cloud Storage Interface

Methods:

upload()
download()

Implement:

GoogleDrive
Dropbox
'''
from abc import ABC, abstractmethod

class Storage(ABC):
  def upload(self):
    pass

  def download(self):
    pass

class GoogleDrive(Storage):
  def upload(self):
    print("Upload to google drive...")

  def download(self):
    print("Download to google drive...")

class DropBox(Storage):
  def upload(self):
    print("Upload to drop box...")

  def download(self):
    print("Download to drop box...")

gd = GoogleDrive()
db = DropBox()

gd.upload()
gd.download()

db.upload()
db.download()
