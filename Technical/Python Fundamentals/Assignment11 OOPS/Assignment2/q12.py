''' 
12. Car Rental System
Problem

Create a car rental platform.

Requirements

Each car:

car number
model
rental price per day
availability
Functionalities
Rent car
Return car
Calculate rent amount
Prevent renting unavailable cars
'''
class Car:
  def __init__(self, car_no, model, rent, availability):
    self.__car_no = car_no
    self.__model = model
    self.__rent = rent
    self.__avalable = availability

  def set_avalable(self, flag):
      self.__avalable = flag

  def get_rent(self):
      return self.__rent

  def get_avalable(self):
    return self.__avalable
class CRS:

  rental_car = []

  def rent_car(self, c1):
    if c1.get_avalable():
      c1.set_avalable(False)
      CRS.rental_car.append(c1)
    else:
      print("Car has already given for rent...")

  def return_car(self, c1):
    if c1 in CRS.rental_car:
      CRS.rental_car.remove(c1)
      c1.set_avalable(True)
    else:
      print("Car not exist")

  def calc_rent(self, c1, day):
    return c1.get_rent() * day

c1 = Car(1111, "m1", 1000, True)

crs = CRS()
crs.rent_car(c1)
print(f"Total rent : {crs.calc_rent(c1, 5)}")
crs.return_car(c1)


