'''
Q3. Execute multiple tasks

Create three functions:
- download_file() – prints Downloading file.
- play_music() – prints Playing music.
- send_email() – prints Sending email.
Execute all three functions using separate threads.
'''
from threading import Thread, current_thread

def download_file():
  print(f"Downloading file...{current_thread().name}")

def play_music():
  print(f"Playing music...{current_thread().name}")

def send_email():
  print(f"Sending email...{current_thread()}")

t1 = Thread(target=download_file)
t2 = Thread(target=play_music)
t3 = Thread(target=send_email)

t1.start()
t2.start()
t3.start()