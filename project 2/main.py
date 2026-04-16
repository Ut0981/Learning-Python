# Number Guessing Game 

import random # to generate random number
n = random.randint(1, 100) # To chose an integer from the set (1 to 100)
a = -1 # have to do this in order to always run while loop for the first time 
guesses = 1 
while(a != n): #will run till a==n and the value of guesses will increases accordingly
    a = int(input("Guess the number: "))
    if(a>n):
        print("Lower number please")
        guesses += 1
    elif(a<n):
        print("Higher number please")
        guesses += 1

print(f"You have guessed the number, {n} correctly in {guesses} attempts")