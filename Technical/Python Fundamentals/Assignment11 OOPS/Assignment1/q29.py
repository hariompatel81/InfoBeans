'''
19. Write a Java program to create a class with methods to search for flights and hotels, and to book and cancel reservations.
'''

class BookTickit:

  flights = {"flight1" : 8, "flight2" : 12}
  hotels = {"hotel1" : 2, "hotel2" : 12}

  def search_flight(self):
    for key, val in BookTickit.flights.items():
      if val > 0 :
        print(f"{key} : {val}")

  def search_hotel(self):
    for key, val in BookTickit.hotels.items():
      if val > 0 :
        print(f"{key} : {val}")

  def book_reservations(self, flight):
    if flight in BookTickit.flights :
      while True:
        seat = int(input("How many seats do you want to book : "))
        if seat <= BookTickit.flights[flight] :
          BookTickit.flights[flight] -= seat
          break
        else :
          print(f"{seat} is not available, try again")
    else :
      print(f"{flight} is not available.")

  def cancel_reservations(self, flight):
    if flight in BookTickit.flights:
      
      seat = int(input("Enter how many seats do you want to cancle :"))
      BookTickit.flights[flight] += seat
        
    else :
      print(f"{flight} is not available.")

t1 = BookTickit()
t1.search_flight()
t1.search_hotel()
t1.book_reservations("flight1")
t1.search_flight()
t1.cancel_reservations("flight1")
t1.search_flight()

# class Flights:
#   def __init__(self, flight_no, number_of_seats, available):
#     self.flight_no = flight_no
#     self.number_of_seats = number_of_seats
#     self.available = available

#   def get_available_seat(self):
#     return self.available

# class Hotels:
#   def __init__(self, hotel_no, number_of_rooms, available):
#     self.hotel_no = hotel_no
#     self.number_of_rooms = number_of_rooms
#     self.available = available

#   def get_available_seat(self):
#     return self.available




  

