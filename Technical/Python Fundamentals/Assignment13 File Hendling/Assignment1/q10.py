'''
10. Student Record System

Store records like:

101 Rahul 85
102 Aman 90

Features:

Add student
Search student
Update marks
'''
print("1. Add student :")
print("2. Search student :")
print("3. Update marks :")

while True:
  choice = int(input("Enter choice : "))
  match choice:
    case 1:
      with open('q10.txt','a+') as file:
        print("Enter student data :")
        file.seek(0)
        lines = [line for line in file.readlines() if line.strip()]
        roll = len(lines) + 101
        name = input("Enter name")
        marks = int(input("Enter marks :"))
        file.write(f"{roll} {name} {marks}\n")

    case 2:
      with open('q10.txt','r') as file:
        roll = int(input("Enter roll no :"))
        data = file.readlines()
        print(data[roll-101])

    case 3:
      with open('q10.txt','r+') as file:
        roll = int(input("Enter current roll no :"))
        updated_rol = int(input("Enter updated roll no :"))
        data = file.read()
        u_data = data.replace(str(roll), str(updated_rol), 1)
        file.seek(0)
        file.truncate()
        print(u_data)
        file.write(u_data)

    case 4:
      break

    case _:
      print("Invalide data! select 1-4")