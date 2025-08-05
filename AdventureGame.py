print(r'''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\ ` . "-._ /_______________|_______
|                   | |o ;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/_____ /
*******************************************************************************
''')
print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.")
# Prompts user to type a direction to travel
direction = input(str("Would you like to go left or right? ")).lower()

# If statement with logical operator to test direction. If user selects right or anything other than left - game over.
if direction == "right" or direction != "left":
    print("Fall into a hole. Game Over")
elif direction == "left":
# Prompts user to select an action i.e., swim or wait.
 sw = input(str("Would you like to swim or wait? ")).lower()

# If statement with logical operator to test action. If user types wait or anything other than swim - game over.
 if sw == "wait" or sw != "swim":
    print("Attacked by trout. Game over")
 elif sw == "swim":
# Prompts user to type a specific door colour
  door = input(str("Choose a door. yellow, red or blue ")).lower()

  if door == "blue":
    print("Eaten by beast. Game over")
  elif door == "red":
    print("Burned by fire. Game over")
  elif door == "yellow":
    print("You win!")
  else:
      print("You have selected an incorrect input. Game over")
