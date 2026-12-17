'''
Q1. Array Problem – Find the Longest Subarray with a Given Sum (20 Marks)
You are given an array of positive integers and a target sum K.

Write a Python program to find the length of the longest contiguous subarray whose sum is equal to the given target sum.

Input:
arr = [1, 2, 3, 1, 1, 1, 1, 2, 3]k = 5


Expected Output:
Longest subarray length: 4
'''

def sum(arr):
  sum = 0
  for ele in arr:
    sum += ele
  return sum

def find_longest_sub_arr_len(arr, k):
    result = 0
    for i in range(len(arr)):
      for j in range(i, len(arr)):
        sub_arr = arr[i:j+1]
        addition = sum(sub_arr)
        if addition == k:
          if len(sub_arr) > result:
            result = len(sub_arr)
    return result

def main():
  try:
    arr = [1, 2, 3, 1, 1, 1, 1, 2, 3]
    k = int(input("Enter target sum : "))
    print(f"Longest subarray length : {find_longest_sub_arr_len(arr, k)}")
  except ValueError as e:
    print("Only integer allowed...")

if __name__ == '__main__':
  main()
