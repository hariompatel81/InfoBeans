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
    print("Hospital stack duties")

class Doctor(HospitalStaff):
  def duties(self):
    print("Doctor duties")

class Nurse(HospitalStaff):
  def duties(self):
    print("Nurse duties")

class Receptionist(HospitalStaff):
  def duties(self):
    print("Receptionist duties")

d1 = Doctor()
d1.duties()

n1 = Nurse()
n1.duties()

r1 = Receptionist()
r1.duties()

