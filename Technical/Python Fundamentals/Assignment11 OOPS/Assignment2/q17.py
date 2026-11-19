'''
17. Electricity Bill System
Problem

Generate electricity bill.

Requirements

Consumer should contain:

consumer id
units consumed
Functionalities
Calculate bill
Add surcharge using static method
Display bill summary
'''

class Consumer:
  def __init__(self, id, units):
    self.__cunsumer_id = id
    self.__units_cunsumed = units

  def get_units(self):
    return self.__units_cunsumed

  def calc_bill(self, units):
    return units*10

  def display(self):
    print(f"Bill : {self.calc_bill(self.__units_cunsumed)}")

  @staticmethod
  def add_surcharge(bill):
    return bill + bill * 0.18

c1 = Consumer(101, 50)
bill = c1.calc_bill(c1.get_units())
c1.display()
print(f"After surcharge : {Consumer.add_surcharge(bill)}")

  