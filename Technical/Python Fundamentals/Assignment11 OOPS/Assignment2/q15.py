'''
15. Cricket Team Management
Problem

Create player management system.

Requirements

Each player:

name
role
runs scored
Functionalities
Update runs
Display statistics
Maintain total players
Additional Challenge

Find highest scorer among all players.
'''
class Player:
  __count = 0
  __all_players = []
  def __init__(self, name, role, score):
    Player.__count += 1
    self.__name = name
    self.__role = role
    self.__score = score
    Player.__all_players.append(self)
  
  def update_score(self, score):
    self.__score = score
    print("Run updated successfully")

  def display(self):
    print(f"{self.__name} \t {self.__role} \t {self.__score}")

  @classmethod
  def total_player(cls):
    return cls.__count

  @classmethod
  def highest_scorer(cls):
    max = float('-inf')
    for i in cls.__all_players:
      if i.__score > max:
        max = i.__score
    return max
    
p1 = Player("Hariom", "All Rounder", 100)
p2 = Player("Shyam", "Better", 50)

p2.update_score(150)
p2.display()
print(f"Total number of Player : {Player.total_player()}")
print(f"Highest score :{Player.highest_scorer()}")


  
