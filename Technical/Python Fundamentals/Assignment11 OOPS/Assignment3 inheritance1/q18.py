'''
18. Vehicle Insurance System
Vehicle
InsuredVehicle
Car

Calculate insurance amount.
'''
from datetime import date
class Vehicle:
  def __init__(self, vehicle_id, brand, model, manufacturing_year):
    self._vehicle_id = vehicle_id
    self._brand = brand
    self._model = model
    self._manufacturing_year = manufacturing_year

  def display_vahicle_details(self):
    print(f"Vehicle Id : {self._vehicle_id}\nName : {self._brand}\nModel : {self._model}\nManufacturing Year : {self._manufacturing_year}")

  def calculate_vahicle_age(self):
    return date.today().year - self._manufacturing_year

class Insuredvehicle(Vehicle):
  def __init__(self, vehicle_id, brand, model, manf_year, ins_com, ins_du, base_ins_am):
    super().__init__(vehicle_id, brand, model, manf_year)
    self._insurance_company = ins_com
    self._insurance_duration = ins_du
    self._base_insurance_amount = base_ins_am

  def display_insurance_details(self):
    super().display_vahicle_details()
    print(f"Insurance Company : {self._insurance_company}\nInsurance Duration : {self._insurance_duration}\nBase Insurance Amount : {self._base_insurance_amount}")

  def calculate_insurance(self):
    return self._base_insurance_amount

class Car(Insuredvehicle):
  def __init__(self, vehicle_id, brand, model, manf_year, ins_com, ins_du, base_ins_am, car_type, engine_capacity, fuel_type):
    super().__init__(vehicle_id, brand, model, manf_year, ins_com, ins_du, base_ins_am)
    self._car_type = car_type
    self._engine_capacity = engine_capacity
    self._fuel_type = fuel_type

  def calculate_insurance(self):
    amount = 0
    if self._car_type == "SUV":
      amount = self._base_insurance_amount + (self._base_insurance_amount * 0.20)
    elif self._car_type == "Sedan":
      amount = self._base_insurance_amount + (self._base_insurance_amount * 0.10)
    elif self._car_type == "Hatchback":
      amount = self._base_insurance_amount + (self._base_insurance_amount * 0.20)
    elif self._car_type == "Electric":
      amount = self._base_insurance_amount - (self._base_insurance_amount * 0.5)
    else:
      amount = self._base_insurance_amount

    if self._engine_capacity > 1500:
      amount += self._base_insurance_amount + (self._base_insurance_amount * 0.20)

    return amount

  def display_car_details(self):
    super().display_insurance_details()
    print(f"Car : {self._car_type}\nEngine Capecity : {self._engine_capacity}\nFuel type : {self._fuel_type}")

  def display_final_insurance(self):
    print(f"Final amount : {self.calculate_insurance()}")

c1 = Car(101, "Toyota", "Fortuner", 2023, "HDFC ERGO", 1, 50000, "SUV", 2000, "Diesel")
c1.display_car_details()
c1.display_final_insurance()
