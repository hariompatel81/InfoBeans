class Time :
  def __init__(self,h,m,s):

    self.__h = h
    self.__m = m
    self.__s = s

    if self.__s >= 60:
      self.__m += self.__s//60
      self.__s = self.__s%60
      
      if self.__m >= 60:
        self.__h += self.__m//60
        self.__m = self.__m%60
        
  def add(self,t1,t2):
    self.__h = t1.__h  + t2.__h
    self.__m = t1.__m + t2.__m
    self.__s = t1.__s + t2.__s

    if self.__s >= 60:
      self.__s -= 60
      self.__m += 1
      if self.__m >= 60:
        self.__m -= 60
        self.__h += 1

    self.display()

  def display(self):
    print(f"{self.__h} : {self.__m} : {self.__s}")

t1 = Time(1,500,500)
t1.display()
t2 = Time(2,500,500)
t2.display()
t3 = Time(0,0,0)
t3.display()
t3.add(t1,t2)
t3.display()