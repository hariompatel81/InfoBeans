'''
40. AI Chatbot System

Methods:

reply()

Implement:

SupportBot
SalesBot
'''
from abc import ABC, abstractmethod

class Chatbot(ABC):
  @abstractmethod
  def reply(self):
    pass

class SupportBot(Chatbot):
  def reply(self):
    print("Support bot reply...")

class SelseBot(Chatbot):
  def reply(self):
    print("Selse bot reply...")

support = SupportBot()
support.reply()

selse = SelseBot()
selse.reply()
