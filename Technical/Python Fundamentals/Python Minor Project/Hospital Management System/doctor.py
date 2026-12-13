from person import Person
import json
class Doctor(Person):
  __counter = 100
  def __init__(self, name, age, gender, contact, specialization, experience, doctor_id = None):
    super().__init__(name, age, gender)

    if doctor_id is None:
      Doctor.__counter += 1
      self.__id = Doctor.__counter
    else:
      self.__id = doctor_id

    self.__contact = contact
    self.__specialization = specialization
    self.__experience = experience

  @property
  def id(self):
    return self.__id

  @classmethod
  def from_dict(cls, dict):
    return cls(dict["Name"], dict["Age"], dict["Gender"], dict["Contact"], dict["Specialization"], dict["Experience"], dict["Doctor ID"])

  def get_doctor(self):
    return {
      "Doctor ID":self.__id,
      "Name":self.__name,
      "Age":self.__age,
      "Gender":self.__gender,
      "Contact":self.__contact,
      "Specialization":self.__specialization,
      "Experience":self.__experience,
    }

  @classmethod
  def set_counter(cls, count):
    cls.__counter = count

  def update_contact(self, contact):
    self.__contact = contact

  def update_experience(self, experience):
    self.__experience = experience 

  def __str__(self):
    return f"Doctor ID : {self.__id} Name : {self.__name} Age : {self.__age} Gender : {self.__gender} Contact : {self.__contact} Experience : {self.__experience} Specialization : {self.__specialization}"
  
class DoctorManagement():
  def __init__(self):
    self.__doctors = {}

  def menu(self):
    print("1. Register")
    print("2. View All")
    print("3. Search")
    print("4. Update")
    print("5. Delete")
    print("6. Exit")

  def register(self, name, age, gender, contact, experience, specialization):
    d = Doctor(name, age, gender, contact, specialization, experience)
    self.__doctors[d.id] = d
    print(f"{d.name} registered successfully...")

  def view_all(self):
    for doctor in self.__doctors.values():
      print(doctor)

  def search(self, id):
    d = self.__doctors.get(id, None)
    if d is None:
      print("Doctor not found...")
    else:
      return d

  def delete(self, id):
    d = self.__doctors.pop(id)
    if d is None:
      print("Doctor not found...")
    else:
      return d

  def update(self, id):
    print("1. Update Contact...")
    print("2. Update Experience...")
    choice = int(input("Enter Choice : "))

    if choice == 1:
      contact = input("Enter contact :")
      self.__doctors[id]["Contact"] = contact

    elif choice == 2:
      experience = float(input("Enter experience :"))
      self.__doctors[id]["Experience"] = experience

    else:
      print("Invalid Input...")
      return False

    print("Operation success! Updated successfully...")
    return True

  def save(self):
    try:
      with open("doctor.json",'w') as f:
        data = {int(doctor_id) : doctor.get_doctor() for doctor_id, doctor in self.__doctors}
        json.dump(data, f)
        print("Operation Success...")
    except Exception as e:
      print(e)

  def load(self):
    try:
      with open("doctor.json","r") as f:
        data = json.load(f)
        self.__doctors = {int(doctor_id) : Doctor.from_dict(dict) for doctor_id, dict in data.items()}

        Doctor.set_counter(max(self.__doctors.keys()))

        print("Data loaded...")

    except Exception as e:
      print(e)
