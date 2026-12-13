'''
6. Hospital Management

Parent:

HospitalStaff

Child:

Doctor
Nurse
Receptionist

Implement duties().
'''
class HospitalStaff:
  def duties(self):
    print("Hospital staff duties")

class Doctor(HospitalStaff):
  def duties(self):
    print("Doctor : Diagnoses patients, prescribes treatment, and performs medical procedures.")

class Nurse(HospitalStaff):
  def duties(self):
    print("Nurse : Monitors patients, administers medicines, and assist doctors.")

class Receptionist(HospitalStaff):
  def duties(self):
    print("Receptionist : Registers patients, manages appointments, and hendles inquiries")

d1 = Doctor()
d1.duties()

n1 = Nurse()
n1.duties()

r1 = Receptionist()
r1.duties()

