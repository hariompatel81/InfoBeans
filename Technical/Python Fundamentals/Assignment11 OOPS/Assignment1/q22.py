'''
12. Write a Java program to create a class called "Airplane" with a flight number, destination, and departure time attributes, and methods to check flight status and delay.
'''
class AirPlane:
  def __init__(self, flight_number, destination, departure_time):
    self.flight_number = flight_number
    self.destination = destination
    self.departure_time = departure_time
    self.status = "on time"
    self.delay = 0

  def check_status(self):
    return self.status

  def check_delay(self):
    if self.delay == 0:
      return "no delay"
    return f"Flight delayed by {self.delay} minuts"

  def update_status(self, status):
    self.status = status

  def update_delay(self, delay):
    self.delay = delay

  def display(self):
    print(f"{self.flight_number}\t{self.destination}\t{self.departure_time}\t{self.status}\t{self.delay}")

a1 = AirPlane("AP100", "Dehli", "10:00 AM")
a1.display()
print(f"Airplane status : {a1.check_status()}")
print(f"Delay : {a1.check_delay()}")
a1.update_delay(15)
print(f"Airplane status : {a1.check_status()}")
print(f"{a1.check_delay()}")
a1.update_status("Delayed")
print(f"Airplane status : {a1.check_status()}")
print(f"{a1.check_delay()}")
a1.display()
    