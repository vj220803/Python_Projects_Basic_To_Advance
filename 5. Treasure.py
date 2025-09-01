'''********************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\` . "-._ /_______________|_______
|                   | |o;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/[TomekK]
********************************************************************************'''

print("Welcome to Treasure Island")
print("Your mission is to find Treasure")
choice1 = input('You\'re at a crossroad,'
                'where do you want to go type "Left" or "Right".=').lower()
if choice1=="left":
    choice2=input('You\'ve come to a lake'
                  'There is an island in the middle of the lake.'
                  'Type "wait" to wait for the boat'
                  'Type "swim" to swim across=').lower()
    if choice2=="wait":
        choice3=input("You arrive at the island unharmed."
                      "There are three doors. One 'red'"
                      "one 'yellow' and one 'blue'."
                      "which colour do you choose?=").lower()
        if choice3=="red":
            print("Room of Fire.GAME OVER!")
        elif choice3=='yellow':
            print("You found the treasure. YOU WIN!")
        elif choice3=="blue":
            print("Room of beasts. GAME OVER!")
        else:
            print("option doesnt exists.")
    elif choice2=="swim":
        print("You are attacked by a shark. GAME OVER!")
    else: 
        print("You entered wrong option.")
elif choice1=="right":
    print("Oops!.You fell into a well. GAME OVER")
else:
    print("Wrong input")

