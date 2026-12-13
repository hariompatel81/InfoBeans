'''
14. Multiple Inheritance Example

Classes:

Father
Mother
Child(Father, Mother)

Access methods from both.
'''
class Father:
  def __init__(self, father_name, father_occupetion):
    self._father_name = father_name
    self._father_occupetion = father_occupetion

  def display_father_details(self):
    print("======= Father Details =======")
    print(f"Father name : {self._father_name}\nFather occupetion : {self._father_occupetion}")
    self.father_hobby()

  def father_hobby(self):
    print("Hobby : Teaching")

class Mother:
  def __init__(self, mother_name, mother_occupetion):
    self._mother_name = mother_name
    self._mother_occupetion = mother_occupetion

  def mother_hobby(self):
    print("Hobby : Cooking")

  def display_mother_details(self):
    print("======= Mother Details =======")
    print(f"Mother name : {self._mother_name}\nMother occupation : {self._mother_occupetion}")
    self.mother_hobby()

class Child(Father, Mother):
  def __init__(self, child_name, child_age, father_name, father_occupetion, mother_name, mother_occupation):
    self._child_name = child_name
    self._child_age = child_age
    Father.__init__(self, father_name, father_occupetion)
    Mother.__init__(self, mother_name, mother_occupation)

  def display_child_details(self):
    print("======= Child Class =======")
    print(f"Child Name : {self._child_name}\nChild Age : {self._child_age}")

  def display_family_details(self):
    self.display_father_details()
    self.display_mother_details()
    self.display_child_details()

# f1 = Father("Rajesh", "Engineer")
# m1 = Mother("Sunita", "Teacher")
c1 = Child("Hariom", 22, "Rajesh", "Teacher", "Sunita", "Engineer")
c1.display_family_details()
