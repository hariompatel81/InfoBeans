from patient import PatientManagement
from doctor import DoctorManagement

class HospitalManagement:
  def manu(self):
    print("="*50)
    print(f"{" "*10} Hospital Management System")
    print("="*50)
    print("1. Patient Management...")
    print("2. Doctor Management...")
    # print("3. Appointment Management...")
    # print("4. Emergency Management...")
    # print("5. Billing Management...")
    # print("6. Medical Records...")
    # print("7. Hospital Reports...")
    print("8. Exit...")

  def patient_op(self):
    pm = PatientManagement()
    pm.load_patient()
    while True:
      pm.menu()
      try:
        choice = int(input("Enter choice : "))
      except ValueError as e:
        print("only integers are allowed")
      match choice:
        case 1:
          try:
            name = input("Enter name :")
            age = int(input("Enter age :"))
            gender = input("Enter gender :")
            disease = input("Enter disease :")
            contant = input("Enter contact :")
            pm.register(name, age, gender, disease, contant)
            pm.save_patient()
          except ValueError as e:
            print("Invalid type...")

          except Exception as e:
            print(e)

        case 2:
          pm.view_patients()

        case 3:
          try:
            patient_id = int(input("Patient ID : "))
            print(f"Patient : {pm.search_patient(patient_id)}")
          except Exception as e:
            print(e)

        case 4:
          patient_id = int(input("Patient ID : "))                
          result = pm.update_patient(patient_id)
          if result:
            pm.save_patient()

        case 5:
          patient_id = int(input("Patient ID : "))
          pm.delete_patient(patient_id)
          pm.save_patient()

        case 6:
          break

        case _:
          print("Invalid Input")

  def doctor_op(self):
    d = DoctorManagement()
    d.load()
    while True:
      d.menu()

      choice = int(input("Enter Choice :"))

      match choice:
        case 1:
          name = input("Enter name :")
          age = int(input("Enter age :"))
          gender = input("Enter Gender :")
          contact = input("Enter Contact :")
          specialization = input("Enter Spacialization :")
          experience = float(input("Enter Experience :"))
          d.register(name, age, gender, contact, experience, specialization)
          d.save()
        case 2:
          d.view_all()
        case 3:
          id = int(input("Enter id :"))
          d.search(d)
        case 4:
          id = int(input("Enter id :"))
          d.update(d)
          d.save()
        case 5:
          id = int(input("Enter id :"))
          d.delete(d)
          d.save()
        case 8:
          break
        case _:
          print("Invalid Input...")
          
def main():
  hospital = HospitalManagement()
  while True:
    hospital.manu()
    try:
      choice = int(input("Enter choice : "))
  
      match choice :
        case 1 :
          hospital.patient_op()
        case 2 :
          print('Doctor Management...')
        # case 3 :
        #   print('Appointment Management...')
        # case 4 :
        #   print('Emergency Management...')
        # case 5 :
        #   print('Billing Management...')
        # case 6 :
        #   print('Medical Records...')
        # case 7 :
        #   print('Hospital Reports...')
        case 8 :
          break
        case _ :
          print('Invalid input...')

    except ValueError as e:
      print("Invalid Input ! Please enter natural numbers")
    except Exception as e:
      print(e)

if __name__ == '__main__':
  main()
