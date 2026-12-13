'''
15. Word Frequency Counter

Count frequency of each word in a text file.

Example:

Python -> 5
Java -> 2
'''
with open('notes.txt','r')as file:
  inp = input("Enter word : ")

  data = file.read()

  arr = data.strip().split()
  count = 0
  for word in arr:
    if word == inp:
      count += 1

  print(f"Count -> {count}")
