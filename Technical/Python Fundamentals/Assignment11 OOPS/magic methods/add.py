class Operations:
  def __init__(self, b, c):
    self.__b = b
    self.__c = c

  def __add__(self,ref):
    temp = Operations(0,0)
    temp.__b = self.__b + ref.__b
    temp.__c = self.__c + ref.__c
    return temp

  def __str__(self):
    # Whenever Python calls __str__(), it expects a string object in return, not None, an integer, or another object. so instide of printing this result. I have to return it other wise i will get an Error
    # print(f"{self.__b}\t{self.__c}")
    return f"{self.__b}\t{self.__c}"

  
obj1 = Operations(4,5)
obj2 = Operations(3,6)
print(obj1 + obj2) # Operations.__add__(obj1,obj2)

 