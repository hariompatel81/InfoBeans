'''
8. Write a Java program to create class called "TrafficLight" with attributes for color and duration, and methods to change the color and check for red or green.
'''

class TrafficLight:
  def __init__(self, color, duration) :
    self.color = color
    self.duration = duration

  def change_color(self, new_color) :
    self.color = new_color

  def is_red(self) :
    return self.color == "red"

  def is_green(self) :
    return self.color == "green"

tl1 = TrafficLight("red",60)
print(f"is color red? : {tl1.is_red()}")
tl1.change_color("green")
print(f"is color green? : {tl1.is_green()}")