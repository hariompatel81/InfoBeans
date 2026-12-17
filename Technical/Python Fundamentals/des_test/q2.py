'''
Q2. Give a I/P String :- Python is very Simple
    O/p :- nohtyP si yrev elpmiS
'''
def reverse(str):
  l = list(str)
  left = 0 
  right = len(str)-1
  while left < right:
    l[left], l[right] = l[right], l[left]
    left += 1
    right -= 1
  return "".join(l)

def reverse_str_by_word(str):
  result = []
  l = str.split(' ')
  for ele in l:
    result.append(reverse(ele))
  return " ".join(result)

def main():
  str1 = input("Enter String : ")
  print(f"O/p :- {reverse_str_by_word(str1)}")

if __name__ == '__main__':
  main()