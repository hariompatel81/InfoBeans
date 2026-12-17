'''
14. Employee Attendance Tracker
Problem Statement

Attendance calculation differs.

Create:

abstract class Employee

Child:

FullTimeEmployee
PartTimeEmployee
ContractEmployee
'''
from abc import ABC, abstractmethod

class Employee(ABC):
  @abstractmethod
  def calc_attendance(self):
    pass

class FullTimeEmployee(Employee):
  def calc_attendance(self):
    print("FullTimeEmployee...")

class PartTimeEmployee(Employee):
  def calc_attendance(self):
    print("PartTimeEmployee...")

class ContractEmployee(Employee):
  def calc_attendance(self):
    print("ContractEmployee...")

full_time = FullTimeEmployee()
full_time.calc_attendance()

part_time = PartTimeEmployee()
part_time.calc_attendance()

contract = ContractEmployee()
contract.calc_attendance()

