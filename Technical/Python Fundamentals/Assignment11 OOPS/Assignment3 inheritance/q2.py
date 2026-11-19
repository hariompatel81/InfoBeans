'''
2. Vehicle System

Create parent class Vehicle.

Child classes:

Car
Bike
Bus

Add methods:

start()
stop()

'''

class Vehicle:
  def __init__(self, brand, model):
    self

  def start(self):
    print("Start")

  def stop(self):
    print("Stop")

class Car(Vehicle):
  pass

class Bike(Vehicle):
  pass

class Bus(Vehicle):
  pass

c1 = Car()
c1.start()
c1.stop()

b1 = Bike()
b1.start()
b1.stop()

bus = Bus()
bus.start()
bus.stop()
