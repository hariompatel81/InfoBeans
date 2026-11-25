'''
15. Sports Management
Player
CricketPlayer(Player)
Captain(CricketPlayer)

Add captain-specific functionality.
'''
class Player:
  def __init__(self, name, age, jersey_number):
    print(type(self))
    self._age = age
    self._name = name
    self._jersey_number = jersey_number

  def display_player_details(self):
    print(f"Name : {self._name}\nAge : {self._age}\nJersey Number : {self._jersey_number}")

class CricketPlayer(Player):
  def __init__(self,name, age, j, bowling_style, batting_style, total_run):
    print(type(self)) 
    super().__init__(name, age, j)
    self._bowling_style = bowling_style
    self._batting_style = batting_style
    self._total_run= total_run

  def display_cricket_player_details(self):
    super().display_player_details()
    print(f"Bowling Style : {self._bowling_style}\nBatting Style : {self._batting_style}\nTotal Runs : {self._total_run}")

class Captain(CricketPlayer):
  def __init__(self, name, age, j_no, bol_s, bat_s, tr, year_ex):
    print(type(self))
    super().__init__(name, age, j_no, bowling_style=bol_s, batting_style=bat_s, total_run=tr)
    self._year_ex = year_ex 

  def display_captain_details(self):
    super().display_cricket_player_details()
    print(f"Year of Expiriance : {self._year_ex}")

  def assign_field_positions(self, player_name, position):
    print(f"{player_name} is assigned to {position} position.")

  def call_toss(self, decision):
    print(f"{self._name} won the toss and chose to {decision}.")

  def lead_team(self):
    print(f"{self._name} is leading the cricket team.")

c1=Captain("hariom", 22, 45, "spin", "right hand batsman", 456, 3)
c1.display_captain_details()
c1.lead_team()
c1.assign_field_positions("Rahul", "Slip")
c1.call_toss("bat")
