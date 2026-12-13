'''
35. Messaging Application

Methods:

send_message()

Implement:

WhatsApp
Telegram
Signal
'''
from abc import ABC, abstractmethod

class Messaging(ABC):
  @abstractmethod
  def send_message(self):
    pass

class WhatsApp(Messaging):
  def send_message(self):
    print("WhatsApp message...")

class Telegram(Messaging):
  def send_message(self):
    print("Telegram message...")

class Signal(Messaging):
  def send_message(self):
    print("Signal message...")

w = WhatsApp()
w.send_message()
t = Telegram()
t.send_message()
s = Signal()
s.send_message()
