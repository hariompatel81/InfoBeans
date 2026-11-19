'''
7. Hospital Patient Record System
Problem

Create a patient management system.

Requirements

Each patient should contain:

patient id
name
disease
doctor assigned
Functionalities
Display patient details
Change doctor
Count total patients admitted
Additional Task

Create patient from formatted string using class method.
'''
class Patient:
  __count = 0
  def __init__(self, patient_id, name, disease, doctor_assigned):
    self.__patient_id = patient_id
    self.__name = name
    self.__disease = disease
    self.__doctor_assigned = doctor_assigned
    Patient.__count += 1

  def display(self):
    print(f"Patient id : {self.__patient_id} Name : {self.__name} Disease : {self.__disease} Doctore assigned : {self.__doctor_assigned}")

  @classmethod
  def from_string(cls, str):
    patient_id, name, disease, doctor_assigned = str.split("-")
    return cls(int(patient_id), name, disease, doctor_assigned)

  def change_doctore(self, doctore_name):
    self.__doctor_assigned = doctore_name

  @classmethod
  def total_patient(cls):
    return cls.__count

p1 = Patient(101, "n1", "d1", "Dr. Hariom Patel")
p2 = Patient.from_string("101-n2-d2-Dr. Hariom Patel")

print(f"Total Patien : {Patient.total_patient()}")
p1.display()
p1.change_doctore("Dr. Hariom") 
p1.display()   

  

