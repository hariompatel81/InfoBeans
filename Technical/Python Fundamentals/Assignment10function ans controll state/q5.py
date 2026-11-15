'''
5. Number Guessing Game 
Beginner 
Concepts: while, if-else, functions 
Requirements 
Generate a random number from 1 to 100. 
Ask the player to guess the number. 
Display “Too high” or “Too low.” 
Limit the player to seven attempts. 
Display the final result. 
Bonus: Add easy, medium, and hard difficulty levels with different attempt limits. 
'''

import random

def game(random_number):
  for _ in range(7):
    num = int(input("Enter number :"))
    if num > random_number :
      print("To high")
    elif num < random_number :
      print("To low")
    else :
      print("Congratulations!!! you gess corect number...")
      break
  else :
    print("You completed your all 7 attempts...")
    print(f"Correct number is {num}") 

def find_rendum_num():
  num = 0
  while True:
    choice = int(input("Select your choice :"))
    match choice :
      case 1:
        num = random.randint(1,100)
        break

      case 2:
        num = random.randint(1,500)
        break

      case 3:
        num = random.randint(1,1000)
        break

      case _:
        print("\nInvalid Input\n")

  return num

def show_list() :
  print("------ Number Guessing Game ------\n")
  print("Enter 1 for easy range(1-100):")
  print("Enter 2 for medium range(1-500):")
  print("Enter 3 for hard range(1-1000):")

def number_guessing_game() :
  
  show_list()

  random_number = find_rendum_num()

  print("\n Now you will get 7 chance to gess correct number :\n")

  game(random_number)


number_guessing_game()


  

