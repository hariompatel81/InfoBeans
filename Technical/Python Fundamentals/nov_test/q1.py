'''
Q1. Longest Substring Without Repeating Characters

Write a Python program to find the length of the longest substring that contains no repeating characters.

Example:
Input: abcabcbb
Output: 3

Explanation: "abc" is the longest substring.
'''

def find_longest_substring(str):
  if len(str) == 0:
    return ""
  else :
    bucket = set()
    left = 0
    right = 0

    while left < right and left < len(str) and right < len(str):
      if str[right] not in bucket:
        bucket.add(str[right])
        right += 1
      else:
        if str[right] != str[left]:
          pass

str = input("Enter string :")
print(f"Longest sub string : {find_longest_substring(str)}")


# s = "abcabcbb"
# l_sub = ""
# for i in range(len(s)-1):
#   for j in range(i+1, len(s)+1):
#     if len(s[i:j]) == len(set(s[i:j]))
#       for ch in s[i:j]:
#         if count(ch)