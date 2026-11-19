'''
Q3. Longest Palindromic Substring

Write a program to find the longest palindromic substring in a given string.
Input: babad
Output: bab

Note: aba is also a valid answer.
'''

def check_pelindrom(str):
  left = 0
  right = len(str)-1
  l = list(str)
  while left < right:
    if l[left] != l[right]:
      return False
    left += 1
    right -= 1
  return True


def longest_palindromic_substring(str):
  if str:
    longest_sub_string = ""
    for i in range(len(str)-1):
      for j in range(i+1, len(str)):
        sub_str = str[i:j+1]
        result = check_pelindrom(sub_str)
        if result:
          if len(sub_str) > len(longest_sub_string):
            longest_sub_string = sub_str

    return longest_sub_string
  else:
    return ""

str = input("Enter string : ")
print(f"longest sub string is : {longest_palindromic_substring(str)}")











    

    