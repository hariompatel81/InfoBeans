'''
9. Mini Notepad

Create menu:

1. Write File
2. Append File
3. Read File
4. Exit

Use proper file modes for each option.
'''
print('1. Write File')
print('2. Appand File')
print('3. Read File')
print('4. Exit')

while True:
  choice = int(input("Enter choice :"))

  match choice:
    case 1:
      with open('q9.txt','w') as file:
        data = input("Enter data :")
        file.write(data)
    case 2:
      with open('q9.txt','a') as file:
        data = input("Enter data :")
        file.write(data)
    case 3:
      try:
        with open('q9.txt','r') as file:
          print(file.read())
      except FileNotFoundError as e:
        print("File dose not exist. Write something first...")
    case 4:
      break;
    case _:
      print("Invalid choice ! Please enter 1-4...")
