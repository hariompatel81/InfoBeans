'''
3. Employee Management

Base class Employee.

Derived:

Developer
Tester
HR

Calculate salaries differently.
'''
class Employee:

  total_day = 30

  def __init__(self, id, name, working_days):
    self._id = id
    self._name = name
    self._working_days = working_days
    self._salary = 0

  # def get_working_days(self):
  #   return self._working_days

  def set_salary(self, salary):
    self._salary = salary

  def dispaly(self):
    print(f"Id : {self._id} Name : {self._name} Working_days : {self._working_days} Salary : {self._salary}")
    
class Devloper(Employee):
  def __init__(self, id, name, working_days):
    super().__init__(id, name, working_days)

  def calc_salary(self, per_day_free):
    total = self._working_days * per_day_free
    return total + total*0.20

class Tester(Employee):
  def __init__(self, id, name, working_days):
    super().__init__(id, name, working_days)

  def calc_salary(self, per_day_free):
    total = self._working_days * per_day_free
    return total + total*0.15

class HR(Employee):
  def __init__(self, id, name, working_days):
    super().__init__(id, name, working_days)

  def calc_salary(self, per_day_free):
    total = self._working_days * per_day_free
    return total + total*0.10

d1 = Devloper(101, "Hariom Patel", 23)
d1_salary = d1.calc_salary(3000)
d1.set_salary(d1_salary)
d1.dispaly()

t1 = Tester(102, "Harshit", 29)
t1_salary = t1.calc_salary(2000)
t1.set_salary(t1_salary)
t1.dispaly()

hr = HR(103, "Kosiki", 30)
hr_salary = hr.calc_salary(1000)
hr.set_salary(hr_salary)
hr.dispaly()

# print(f"Salary diffrence b/w devloper and tester : {d1.get_salary() - t1.get_salary()}")
# print(f"Salary diffrence b/w devloper and hr : {d1.get_salary() - hr.get_salary()}")
# print(f"Salary diffrence b/w tester and hr : {t1.get_salary() - hr.get_salary()}")