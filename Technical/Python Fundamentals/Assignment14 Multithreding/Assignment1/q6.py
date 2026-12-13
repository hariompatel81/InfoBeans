'''
Q6. Thread with arguments

Create a function that accepts:
- Student name.
- Roll number.
- Marks.
Execute the function using a thread and pass arguments using args.
'''
from threading import Thread, current_thread

def student(name, roll, marks):
  print(f"Name : {name} Roll No : {roll} Marks : {marks}")

t1 = Thread(target=student, args=["Hariom",1000,99.99])
t2 = Thread(target=student, args=["Hary",1000,99.99])
t3 = Thread(target=student, args=["Hii",1000,99.99])

t1.start()
t2.start()
t3.start()