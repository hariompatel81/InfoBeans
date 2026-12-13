'''
4. Append User Input

Using a+ mode:

Ask user for a sentence
Append it to a file
Display complete file content
'''
with open('q4.txt','a+') as file:

  data = input("Enter any sentence : ")
  file.write(data + "\n")
  file.seek(0)
  print(f"data : {file.read()}")
