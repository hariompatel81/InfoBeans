'''
8. Line Number Writer

Using a+ mode:

Append lines like:

1. Apple
2. Mango
3. Banana

Automatically maintain numbering.
'''
with open('q8.txt','a+') as file:
  file.seek(0)
  start_line = len(file.readlines()) + 1
  for i in range(start_line, start_line + 4):
    data = f"{i}. " + input("Data :") + "\n"
    file.write(data)
  
# with open("q8.txt","a+") as f:
#     f.seek(0)
#     print(f.tell())
#     start_num=len(f.readlines())+1
#     print(start_num)
#     for i in range(start_num,start_num+4):
#         f.write(f"{i}. ")
#         num=input(f"enter fruit name for {i}")
#         f.write(f"{num}\n")
#         print("add successfully")



