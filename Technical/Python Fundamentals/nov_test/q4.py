'''
Q4. String Compression

Write a program to compress a string by replacing consecutive repeated characters with the character followed by its frequency.
Input: aaabbccccdaa

Output: a3b2c4d1a2
'''

def compress_string(str):
  if len(str) == 0:
    print("String is empty...")
    return ""
  elif len(str) == 1:
    return str+"1"
  else:
    count = 1
    for i in range(len(str)):
      if str[i] == str[i+1]:
        pass
