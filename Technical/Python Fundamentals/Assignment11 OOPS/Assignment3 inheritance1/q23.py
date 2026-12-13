'''
23. Notification System

Abstract:

Notification

Derived:

EmailNotification
SMSNotification
PushNotification
'''
from abc import ABC, abstractmethod
class Notification(ABC):
  @abstractmethod
  def send_notification(self):
    pass

class EmailNotification(Notification):
  def send_notification(self, message):
    print(f"Email sent successfully... : {message}")

class SMSNotification(Notification):
  def send_notification(self, message):
    print(f"SMS sent successfully... : {message}")

class PushNotification(Notification):
  def send_notification(self, message):
    print(f"Push notification sent successfully... : {message}")

email = EmailNotification()
sms = SMSNotification()
pn = PushNotification()

email.send_notification("Hii...")
sms.send_notification("Hii...")
pn.send_notification("Hii...")
