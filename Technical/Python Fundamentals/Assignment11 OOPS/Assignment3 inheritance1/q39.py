'''
39. Navigation System

Methods:

navigate()

Implement:

GoogleMaps
AppleMaps
'''
from abc import ABC, abstractmethod
class Navigation(ABC):
  @abstractmethod
  def navigate(self):
    pass

class GoogleMaps(Navigation):
  def navigate(self):
    print("GoogleMaps navigate...")

class AppleMaps(Navigation):
  def navigate(self):
    print("AppleMaps navigate...")

gm = GoogleMaps()
gm.navigate()
am = AppleMaps()
am.navigate()
