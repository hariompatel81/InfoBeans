'''
33. Smart Home Devices

Methods:

turn_on()
turn_off()

Implement:

SmartFan
SmartLight
SmartAC
'''
from abc import ABC, abstractmethod

class Device(ABC):
  @abstractmethod
  def turn_on(self):
    pass

  @abstractmethod
  def turn_off(self):
    pass

class SmartFan(Device):
  def turn_on(self):
    print("SmartFan turn on...")

  def turn_off(self):
    print("SmartFan turn off...")

class SmartLight(Device):
  def turn_on(self):
    print("SmartLight turn on...")

  def turn_off(self):
    print("SmartLight turn off...")

class SmartAC(Device):
  def turn_on(self):
    print("SmartAC turn on...")

  def turn_off(self):
    print("SmartAC turn off...")

sf = SmartFan()
sl = SmartLight()
sac = SmartAC()

sf.turn_on()
sf.turn_off()

sl.turn_on()
sl.turn_off()

sac.turn_on()
sac.turn_off()
