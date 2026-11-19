'''
Q2. String Anagram

Write a program to check whether two given strings are anagrams of each other.

Anagrams contain the same characters with the same frequency, but in a different order.
Input:
String 1: listen
String 2: silent

Output: Anagram

Do not use sorted().
'''

def is_check_anagram(str1, str2):
  if len(str1) != len(str2):
    return "Not Anagram"
  else :
    s1 = {}
    for i in str1:
      s1[i] = s1.get(i, 0) + 1

    s2 = {}
    for i in str2:
      s2[i] = s2.get(i, 0) + 1

    for i in s1:
      if i in s2:
        if s1[i] != s2[i]:
          return "Not Anagram"
      else:
        return "Not Anagram"
    else:
      return "Anagram"

str1 = input("Enter string 1 :")
str2 = input("Enter string 2 :")

print(f"Output : {is_check_anagram(str1, str2)}")



