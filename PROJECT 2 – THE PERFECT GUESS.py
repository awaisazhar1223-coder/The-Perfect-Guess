'''===== ===== ===== <<< [ PROJECT 2 - THE PERFECT GUESS ] >>> ==== ==== ====='''

'''
MISSION :

We are going to write a program that generates a random number and asks the user to
guess it.
If the player's guess is higher than the actual number, the program displays “Lower
number please”. Similarly, if the user's guess is too low, the program prints “higher
number please” When the user guesses the correct number, the program displays the
number of guesses the player used to arrive at the number.

Hint: Use the random module.
'''

import random

comp_guess = random.randint(1,100)
gusses = 0

print("\n🎯 Welcome to the Number Guessing Game!")
print("--> Hi, I'm Computer")
print("--> I have selected a number between 1 and 100. Try to guess it!")

while True:
   try:
      guess = int(input("\nGuess a Number: "))
      gusses += 1

      if (guess == comp_guess):
        print(f"You Guess Correct Number. {guess}")
        print(f"Number of Gussess It Takes You To Find Number --> {gusses}\n")
        break
   
      elif(guess > comp_guess):
        print("Lower Number Please")

      elif(guess < comp_guess):
        print("Higher Number Please")
   
   except ValueError:
       print("Please Enter a Valid Value")