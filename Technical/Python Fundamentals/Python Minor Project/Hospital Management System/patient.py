from datetime import date
from person import Person
import json

class Patient(Person):

  __counter = 1000

  def __init__(self, name, age, gender, disease, contact_details, registration_date=None, patient_id=None):
    super().__init__(name, age, gender)

    if patient_id is None:
      Patient.__counter += 1
      self.__id = Patient.__counter
    else:
      self.__id = patient_id

    self.__disease = disease
    self.__contact_details = contact_details

    if registration_date is None:
      registration_date = date.today().strftime('%d/%m/%Y')

    self.__registration_date = registration_date

  @property
  def id(self):
    return self.__id

  @classmethod
  def from_dict(cls, d):
    return cls(d["Name"], d["Age"], d["Gender"], d["Disease"], d["Contact Details"], d["Registration Date"], d["Patient ID"])

  def get_details(self):
    return {
      "Patient ID" : self.__id,
      "Name" : self.name,
      "Age" : self.age,
      "Gender" : self.gender,
      "Disease" : self.__disease,
      "Contact Details" : self.__contact_details,
      "Registration Date" : self.__registration_date
    } 

  def update_disease(self, disease):
    self.__disease = disease

  def update_contact(self, contact):
    self.__contact_details = contact

  @classmethod
  def set_counter(cls, count):
    cls.__counter = count
    
  def __str__(self):
    return f"ID : {self.__id} Name : {self.name} Age : {self.age} Gender : {self.gender} Disease : {self.__disease} Contact Details : {self.__contact_details} Registration Date : {self.__registration_date}"

class PatientManagement:

  def __init__(self):
    self.__patients = {}

  def menu(self):
    print("="*50)
    print(f"{" "*15} Patient Management")
    print("="*50)
    print('1. Register Patient...')
    print('2. View All Patients...')
    print('3. Search Patient...')
    print('4. Update Patient...')
    print('5. Delete Patient...')
    print('6. Back to Main Menu...')

  def register(self, name, age, gender, disease, contact):
    try:
      p = Patient(name, age, gender, disease, contact)
      self.__patients[p.id] = p

      print(f"{p.name} Registered successfully... ")
    except Exception as e:
      print(e)

  def view_patients(self):
    for patient in self.__patients.values():
      print(patient)

  def search_patient(self, patient_id):
    return self.__patients.get(patient_id, None)

  def update_patient(self, id):
    p = self.__patients.get(id, None)  

    if p is None:
      print("Patient not exist...")
    else :
      print('1. Update disease')
      print('2. Update Contact ')

      choice = input("Enter Choice")

      if choice == '1':
        disease = input("Enter new disease : ")
        self.__patients[id].update_disease(disease)

      elif choice == '2':
        contact = input("Enter new contact : ")
        self.__patients[id].update_contact(contact)

      else :
        print("Invalid Contact...")
        return False

      print('Patient updated successfully...')
      return True
    
  def delete_patient(self, id):
    print(f"Deleted Patient : {self.__patients.pop(id)}")
    
  def save_patient(self):
    try:
      with open("patients.json",'w') as f:
        data = {pid : p.get_details() for pid, p in self.__patients.items()}
        json.dump(data, f, indent=4)
        print('operation success...')  
    except Exception as e:
      print(e)  

  def load_patient(self):
    try:
      with open('patients.json','r') as f:
        data = json.load(f)
        self.__patients = {int(patient_id) : Patient.from_dict(details) for patient_id, details in data.items()}

        Patient.set_counter(max(self.__patients.keys()))

      print('data loaded...')
    except Exception as e:
      print(e)
