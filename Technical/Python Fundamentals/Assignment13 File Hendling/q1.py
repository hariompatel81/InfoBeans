try:
  #default curser position is 0 in case of read
  # and if file not exist so we will get error - FileNotFoundError
  file = open("temp.txt", "rb") # open function takes two perameters first - filename and sec- mode
  # if we don't provide mode so the difault mode is "r"
  print(file.tell()) # it return corser position
  print(file.seek(8)) # it move curser position

  print(file.read()) # we read data
  file.seek(0)
  print(file.readlines()) # we read date line by line
  
except Exception as e:
  print(e)


f = open("temp.txt",'r') # curser pos - 0 || FileNotExistError - if file not exist
f = open("temp.txt",'w') # curser pos - 0 || create file if not exist || if file exist so venish all the data
f = open("temp.txt",'a') # curser pos - EOF || create file if not exist
f = open("temp.txt","r+") # read-write in any order|| in case of write it won't vanish data || curser pos - 0 || if we write data first so start replacing data from 0 pos || if we read first than write so write data from EOF || FileNotFoundError - if file not exist
f = open("temp.txt","w+") # write-read in any order|| if file not exist so it will create file || if file already exist so it will vanish all data || so fist do write operation than read if you will do read fist so you won't get anything becouse in "w+" mode your file is empty so it won't make any sense to perform right operation fisrt || default curser position is 0
f = open("temp.txt","a+") # append read in any order|| create file if not exist and curser pos - 0 ||  if file exist curser pos - EOF
f = open("temp.txt","x") # exclusive mode || cursor pos - 0 || create file and open for write operation || FileExistError - if file exist

f = open("temp.txt","rb") # read-binary read data in the form of bytes || curser pos - 0 || FileNotExistError - if file not exist
f = open("temp.txt","wb") # write-binary || create file if not exist || vanish all data if file not exist || default curser pos - 0 ||  
f = open("temp.txt","ab") # append-binary || create file if not exist , curser pos - 0 || if file exist , curser pos - EOF
f = open("Hariom_Patel_Resume.pdf","r+b") # read-write-binary || curser pos - 0 || FileNotFoundError - if not exist
f = open("temp.txt","w+b") # write-read-binary || curser pos - 0 || 
f = open("temp.txt","a+b") # append read in any order|| create file if not exist and curser pos - 0 ||  if file exist curser pos - EOF
f = open("temp.txt","xb") # exclusive-binary || FileExistError - if file exist || curser pos - 0
