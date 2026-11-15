class Operations:
  def __init__(self, b, c):
    self.__b = b
    self.__c = c

  def __eq__(self,ref):
    if self.__b == ref.__b and self.__c == ref.__c :
      return True
    return False
    

  def __str__(self):
    # Whenever Python calls __str__(), it expects a string object in return, not None, an integer, or another object. so instide of printing this result. I have to return it other wise i will get an Error
    # print(f"{self.__b}\t{self.__c}")
    return f"{self.__b}\t{self.__c}"

  
obj1 = Operations(4,5)
obj2 = Operations(4,5)
print(obj1 == obj2)

 