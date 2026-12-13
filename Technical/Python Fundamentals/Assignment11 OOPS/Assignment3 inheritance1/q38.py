'''
38. File Compression Tool

Methods:

compress()

Implement:

ZIPCompression
RARCompression
'''
from abc import ABC, abstractmethod

class FileCompression(ABC):
  @abstractmethod
  def compress(self):
    pass

class ZIPCompression(FileCompression):
  def compress(self):
    print("ZIPCompression...")

class RARCompression(FileCompression):
  def compress(self):
    print("RARCompression...")

zip = ZIPCompression()
zip.compress()

rar = RARCompression()
rar.compress()
