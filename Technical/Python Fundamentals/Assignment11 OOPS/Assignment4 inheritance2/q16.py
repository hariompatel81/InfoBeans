'''
16. Hospital Billing System
Problem Statement

Hospital charges differ by patient type.

Create:

abstract class Patient

Child:

GeneralPatient
ICUPatient
EmergencyPatient
'''
from abc import ABC, abstractmethod

class Patient(ABC):
  def __init__(self, patient_id, name, type):
    self.__petient_id = patient_id
    self.__name = name
    self.__type = type

  @property
  def petient_id(self):
    return self.__petient_id

  @property
  def name(self):
    return self.__name

  @property
  def type(self):
    return self.__type

  @abstractmethod
  def calc_charge(self):
    pass

class GeneralPatient(Patient):
  def __init__(self, patient_id: int, name: str, days_admitted: int, daily_rate: float = 1500.0, doctor_fee: float = 500.0):
    super().__init__(patient_id, name, "General")
    self.days_admitted = days_admitted
    self.daily_rate = daily_rate
    self.doctor_fee = doctor_fee

  def calc_charge(self):
    return (self.days_admitted * self.daily_rate) + self.doctor_fee

class ICUPatient(Patient):
  def __init__(self, patient_id: int, name: str, days_in_icu: int, icu_daily_rate: float = 8000.0, ventilator_charge: float = 3500.0):
    super().__init__(patient_id, name, "ICU")
    self.days_in_icu = days_in_icu
    self.icu_daily_rate = icu_daily_rate
    self.ventilator_chatge = ventilator_charge

  def calc_charge(self):
    return self.days_in_icu * (self.icu_daily_rate + self.ventilator_chatge)

class EmergencyPatient(Patient):
  def __init__(self, patient_id: int, name: str, hours_stayed: float, emergency_fee: float = 2500.0, hourly_rate: float = 400.0, lab_tests: float = 1200.0):
    super().__init__(patient_id, name, "Emergency")
    self.hours_stayed = hours_stayed
    self.emergency_fee = emergency_fee
    self.hourly_rate = hourly_rate
    self.lab_tests = lab_tests

  def calc_charge(self):
    return self.emergency_fee + (self.hours_stayed * self.hourly_rate) + self.lab_tests

general = GeneralPatient(101, "Aarav", days_admitted=3)
print(f"General Patient Charges : {general.calc_charge()}")

icu = ICUPatient(102, "Diya", days_in_icu=2)
print(f"ICU Patient Charges : {icu.calc_charge()}")

emergency = EmergencyPatient(103, "Rohan", hours_stayed=5, lab_tests=2000.0)
print(f"Emergency Patient Charges : {emergency.calc_charge()}")

  