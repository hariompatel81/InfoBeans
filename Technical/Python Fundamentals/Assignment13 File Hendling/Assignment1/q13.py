'''
13. Log System

Using a+:

Maintain log entries with timestamps.

Example:

[10:30] User Login
'''
from datetime import datetime
with open('q13.txt','a+') as file:
  timestamp = datetime.now().strftime("%H:%M")
  log = f"{timestamp} User Login\n"
  file.write(log)
  file.seek(0)
  print(file.read())

