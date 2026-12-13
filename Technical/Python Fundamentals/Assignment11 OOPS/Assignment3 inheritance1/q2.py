'''
2. Vehicle System

Create parent class Vehicle.

Child classes:

Car
Bike
Bus

Add methods:

start()
stop()

'''

class Vehicle:
  def __init__(self, brand, model):
    self.__brand = brand
    self.__model = model 

  @property
  def brand(self):
    return self.__brand

  @property
  def model(self):
    return self.__model

  @brand.setter
  def brand(self, brand):
    self.__brand = brand

  @model.setter
  def model(self, model):
    self.__model = model

  def start(self):
    print("Start")

  def stop(self):
    print("Stop")

class Car(Vehicle):
  def __init__(self, brand, model):
    super().__init__(brand, model)

  def start(self):
    print("Car Start")

  def stop(self):
    print("Car Stop")

class Bike(Vehicle):
  def __init__(self, brand, model):
    super().__init__(brand, model)

  def start(self):
    print("Bike Start")

  def stop(self):
    print("Bike Stop")
    
class Bus(Vehicle):
  def __init__(self, brand, model):
    super().__init__(brand, model)

  def start(self):
    print("Bus Start")

  def stop(self):
    print("Bus Stop")

c1 = Car("BMW", "sedans")
print(c1.brand)
print(c1.model)
c1.model = "SUV"
print(c1.brand)
print(c1.model)
c1.start()
c1.stop()

print()
b1 = Bike("Hero", "HF 100")
print(b1.brand)
print(b1.model)
b1.model = "HF Deluxe"
print(b1.brand)
print(b1.model)
b1.start()
b1.stop()

print()
bus = Bus("Tata Moters", "Tata Starbus")
print(bus.brand)
print(bus.model)
bus.model = "Tata Ultra"
print(bus.brand)
print(bus.model)
bus.start()
bus.stop()
