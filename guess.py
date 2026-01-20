#This is the guess the number game
import random

guesses = 0
number = random.randint(1, 20)

print("Hello , What is your name ? ")
myName = input()
print('Well, '+myName+', I am thinking of a number between 1 and 20.')

for guesses in range(6):
    print('Take a guess')
    guess = input()
    guess = int(guess)
    
    if guess < number:
        print("Your guess is too low.")
    elif guess > number:
        print("Your guess is too high.")
    elif guess == number:
        break

if guess == number:
    guesses = str(guesses + 1)
    print('Good job, '+myName+'! You guessed my number in ' + guesses + ' guesses')
    
if guess != number:
    number = str(number)
    print('Nope. The number I was thinking of was '+number+'.')