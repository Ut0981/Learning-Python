# Snake, Water and Gun Game
# Snake = 1, Water = -1, Gun = 0
# We have to give input as s(snake), w(water), g(gun)

import random #helps to generate random number

computer = random.choice([-1, 0, 1]) #helps to choose the random generated no. from the list
youstr = input("Enter your choice: ")
youDict = {"s" : 1, "w" : -1, "g" : 0}
reverseDict = {1: "Snake", -1: "Water", 0: "Gun"}


you = youDict[youstr]

print(f"You chose: {reverseDict[you]}\nComputer chose: {reverseDict[computer]}")

if(computer == you):
    print("Its a draw")

else:

    if(computer == -1 and you ==1):
        print("You Win!")

    elif(computer == -1 and you == 0):
        print("You Lose!")

    elif(computer ==1 and you ==-1):
        print("You Lose!")

    elif(computer ==1 and you ==0):
        print("You Win!")

    elif(computer == 0 and you == -1):
        print("You Win!")

    elif(computer == 0 and you ==1):
        print("You Lose!")

    else:
        print("Something went wrong!")